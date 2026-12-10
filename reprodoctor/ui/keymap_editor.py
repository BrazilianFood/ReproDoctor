"""Editor visual do keymap — o mesmo poder do keymap.conf, com rede de proteção."""

from collections import Counter

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QKeySequence
from PyQt5.QtWidgets import (QAbstractItemView, QCompleter, QDialog, QDialogButtonBox, QHBoxLayout,
                             QHeaderView, QKeySequenceEdit, QLabel, QLineEdit, QMessageBox, QPushButton,
                             QTabWidget, QTableWidget, QTableWidgetItem, QTreeWidget, QTreeWidgetItem,
                             QVBoxLayout, QWidget)

from .. import keymap
from ..commands import split_commands, tokenize
from ..paths import edit_text_file


class KeyCaptureDialog(QDialog):
    def __init__(self, parent=None, current=""):
        super().__init__(parent)
        self.setWindowTitle("Gravar atalho")
        lay = QVBoxLayout(self)
        info = QLabel("Pressione a combinação. Para um acorde, pressione até 4 teclas em sequência.\n"
                      "A gravação termina após 1 segundo sem teclas.")
        info.setObjectName("Muted")
        info.setWordWrap(True)
        self.edit = QKeySequenceEdit(QKeySequence(current, QKeySequence.PortableText))
        lay.addWidget(info)
        lay.addWidget(self.edit)
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        lay.addWidget(bb)
        self.edit.setFocus()

    def key(self):
        return self.edit.keySequence().toString(QKeySequence.PortableText)


class KeymapEditor(QDialog):
    def __init__(self, window):
        super().__init__(window)
        self.win = window
        self.setWindowTitle("Atalhos de teclado")
        self.resize(900, 620)
        root = QVBoxLayout(self)
        tabs = QTabWidget()
        root.addWidget(tabs, 1)

        # ── aba Atalhos ────────────────────────────────────────────────
        page = QWidget()
        v = QVBoxLayout(page)
        top = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setObjectName("Search")
        self.search.setPlaceholderText("Filtrar por tecla ou comando…")
        self.search.textChanged.connect(self._filter)
        self.status = QLabel("")
        self.status.setObjectName("Muted")
        top.addWidget(self.search, 1)
        top.addWidget(self.status)
        v.addLayout(top)
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Tecla", "Comando", "Descrição"])
        self.table.verticalHeader().hide()
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        hh = self.table.horizontalHeader()
        hh.setSectionResizeMode(0, QHeaderView.Interactive)
        hh.setSectionResizeMode(1, QHeaderView.Stretch)
        hh.setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.setColumnWidth(0, 190)
        self.table.itemChanged.connect(self._validate)
        self.table.cellDoubleClicked.connect(lambda r, c: self.capture(r) if c == 0 else None)
        v.addWidget(self.table, 1)
        row = QHBoxLayout()
        for text, fn in (("Novo atalho", self.add_row), ("Gravar tecla…", lambda: self.capture()),
                         ("Duplicar", self.duplicate), ("Remover", self.remove),
                         ("Restaurar padrões", self.restore_defaults), ("Editar como texto", self.edit_text)):
            b = QPushButton(text)
            b.clicked.connect(fn)
            row.addWidget(b)
        row.addStretch(1)
        v.addLayout(row)
        tabs.addTab(page, "Atalhos")

        # ── aba Comandos ───────────────────────────────────────────────
        cpage = QWidget()
        cv = QVBoxLayout(cpage)
        hint = QLabel("Todos os comandos disponíveis. Duplo clique para criar um atalho. "
                      "Argumentos entre <> são obrigatórios, entre [] opcionais.")
        hint.setObjectName("Muted")
        hint.setWordWrap(True)
        cv.addWidget(hint)
        self.cmds = QTreeWidget()
        self.cmds.setHeaderLabels(["Comando", "Uso", "Descrição", "Teclas", "Origem"])
        self.cmds.setRootIsDecorated(False)
        self.cmds.setAlternatingRowColors(True)
        for c in window.commands.all(include_hidden=True):
            it = QTreeWidgetItem([c.title, c.usage(), c.doc or c.category, ", ".join(window.keys_for(c.id)), c.source])
            it.setData(0, Qt.UserRole, c.id)
            self.cmds.addTopLevelItem(it)
        for i in range(5):
            self.cmds.resizeColumnToContents(i)
        self.cmds.itemDoubleClicked.connect(self._from_command)
        cv.addWidget(self.cmds, 1)
        self.tabs = tabs
        tabs.addTab(cpage, f"Comandos ({len(window.commands.all(include_hidden=True))})")

        bb = QDialogButtonBox()
        save = bb.addButton("Salvar e aplicar", QDialogButtonBox.AcceptRole)
        save.setObjectName("Primary")
        bb.addButton("Fechar", QDialogButtonBox.RejectRole)
        bb.accepted.connect(self.save)
        bb.rejected.connect(self.reject)
        root.addWidget(bb)

        self.completer = QCompleter([c.id for c in window.commands.all(include_hidden=True)], self)
        self._load(keymap.load())

    # ----------------------------------------------------------------
    def _load(self, entries):
        self.table.blockSignals(True)
        self.table.setRowCount(0)
        for key, line in entries:
            self._append(key, line)
        self.table.blockSignals(False)
        self._validate()

    def _append(self, key, line):
        r = self.table.rowCount()
        self.table.insertRow(r)
        self.table.setItem(r, 0, QTableWidgetItem(key))
        self.table.setItem(r, 1, QTableWidgetItem(line))
        desc = QTableWidgetItem("")
        desc.setFlags(desc.flags() & ~Qt.ItemIsEditable)
        self.table.setItem(r, 2, desc)
        return r

    def _describe(self, line):
        names = []
        for part in split_commands(line):
            try:
                toks = tokenize(part)
            except ValueError:
                return None
            if not toks:
                continue
            c = self.win.commands.get(toks[0])
            if c is None:
                return None
            names.append(c.title)
        return " → ".join(names)

    def _validate(self, *_):
        self.table.blockSignals(True)
        keys = [keymap.normalize_key(self.table.item(r, 0).text()) for r in range(self.table.rowCount())]
        dup = {k for k, n in Counter(keys).items() if n > 1 and k}
        danger = QColor(self.win.tokens["danger"])
        normal = QColor(self.win.tokens["text"])
        bad = 0
        for r in range(self.table.rowCount()):
            k = keys[r]
            line = self.table.item(r, 1).text()
            desc = self._describe(line)
            self.table.item(r, 2).setText(desc if desc is not None else "comando desconhecido")
            okk = bool(k) and not QKeySequence(k, QKeySequence.PortableText).isEmpty()
            self.table.item(r, 0).setForeground(danger if (k in dup or not okk) else normal)
            self.table.item(r, 1).setForeground(danger if desc is None else normal)
            bad += (k in dup) + (desc is None)
        self.status.setText(f"{self.table.rowCount()} atalhos" + (f" · {bad} problema(s)" if bad else " · tudo certo"))
        self.table.blockSignals(False)

    def _filter(self, text):
        t = text.lower()
        for r in range(self.table.rowCount()):
            hay = " ".join(self.table.item(r, c).text().lower() for c in range(3))
            self.table.setRowHidden(r, bool(t) and t not in hay)

    def add_row(self, line=""):
        r = self._append("", line)
        self.table.scrollToItem(self.table.item(r, 0))
        self.table.selectRow(r)
        self.capture(r)

    def capture(self, row=None):
        r = self.table.currentRow() if row is None else row
        if r < 0:
            return
        dlg = KeyCaptureDialog(self, self.table.item(r, 0).text())
        if dlg.exec_() and dlg.key():
            self.table.item(r, 0).setText(dlg.key())
            if not self.table.item(r, 1).text():
                self.table.editItem(self.table.item(r, 1))
        self._validate()

    def duplicate(self):
        r = self.table.currentRow()
        if r >= 0:
            self.add_row(self.table.item(r, 1).text())

    def remove(self):
        rows = sorted({i.row() for i in self.table.selectedItems()}, reverse=True)
        for r in rows:
            self.table.removeRow(r)
        self._validate()

    def restore_defaults(self):
        if QMessageBox.question(self, "Restaurar padrões",
                                "Substituir a tabela pelos atalhos padrão? (só vale ao salvar)") == QMessageBox.Yes:
            self._load(keymap.default_entries())

    def edit_text(self):
        edit_text_file(keymap.path())

    def _from_command(self, it):
        cid = it.data(0, Qt.UserRole)
        c = self.win.commands.get(cid)
        self.tabs.setCurrentIndex(0)
        self.add_row(cid + (" " if c and "<" in c.args else ""))

    def save(self):
        entries = []
        for r in range(self.table.rowCount()):
            k = keymap.normalize_key(self.table.item(r, 0).text())
            line = self.table.item(r, 1).text().strip()
            if k and line:
                entries.append((k, line))
        keymap.save(entries)
        self.win.reload_keymap()
        self.win.osd(f"{len(entries)} atalhos aplicados", "keyboard")
        self.accept()
