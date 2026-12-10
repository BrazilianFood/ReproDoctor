"""Paleta de comandos (Ctrl+K) — herdeira do Sublime Text e do M-x do Emacs.

Digite parte de um nome para buscar; digite um comando com argumentos
(``speed 1.3``, ``sleep 25``, ``bind F12 "osd oi"``) para executá-lo direto.
"""

from PyQt5.QtCore import QEvent, Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QDialog, QFrame, QLineEdit, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QHeaderView

from ..commands import split_commands, tokenize


def fuzzy(query, text):
    """Pontuação de subsequência: maior = melhor; None = não casa."""
    q, t = query.lower(), text.lower()
    if not q:
        return 0
    if q in t:
        return 1000 - t.index(q) * 3 - len(t) * 0.1
    score, ti, last = 0, 0, -2
    for ch in q:
        ti = t.find(ch, ti)
        if ti < 0:
            return None
        score += 10 if ti == last + 1 else 1
        if ti == 0 or t[ti - 1] in " -_":
            score += 6
        last = ti
        ti += 1
    return score - len(t) * 0.05


class CommandPalette(QDialog):
    def __init__(self, window):
        super().__init__(window, Qt.Dialog | Qt.FramelessWindowHint)
        self.win = window
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_DeleteOnClose)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        frame = QFrame()
        frame.setObjectName("Palette")
        outer.addWidget(frame)
        lay = QVBoxLayout(frame)
        lay.setContentsMargins(6, 4, 6, 8)
        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Busque ou digite um comando…  ex.: speed 1.3 · sleep 25 · theme Marfim")
        self.edit.textChanged.connect(self.populate)
        self.edit.installEventFilter(self)
        self.edit.returnPressed.connect(self.accept_current)
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setColumnCount(3)
        self.tree.setFrameShape(QFrame.NoFrame)
        self.tree.setStyleSheet("QTreeWidget { background: transparent; border: none; }"
                                "QTreeWidget::item { padding: 6px 4px; border-radius: 6px; }")
        hdr = self.tree.header()
        hdr.setSectionResizeMode(0, QHeaderView.Stretch)
        hdr.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        hdr.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.tree.itemActivated.connect(lambda *_: self.accept_current())
        lay.addWidget(self.edit)
        lay.addWidget(self.tree)
        w = min(720, int(window.width() * 0.8))
        self.resize(w, 460)
        g = window.geometry()
        self.move(g.x() + (g.width() - w) // 2, g.y() + 70)
        self.populate("")

    def eventFilter(self, obj, ev):
        if obj is self.edit and ev.type() == QEvent.KeyPress:
            k = ev.key()
            if k in (Qt.Key_Down, Qt.Key_Up, Qt.Key_PageDown, Qt.Key_PageUp):
                self.tree.keyPressEvent(ev)
                return True
            if k == Qt.Key_Escape:
                self.reject()
                return True
            if k == Qt.Key_Tab:
                it = self.tree.currentItem()
                if it and it.data(0, Qt.UserRole + 1):
                    self.edit.setText(it.data(0, Qt.UserRole + 1) + " ")
                return True
        return super().eventFilter(obj, ev)

    def _add(self, title, usage, keys, line, cmd_id=None, accent=False):
        it = QTreeWidgetItem([title, usage, keys])
        it.setData(0, Qt.UserRole, line)
        it.setData(0, Qt.UserRole + 1, cmd_id)
        muted = QColor(self.win.tokens["muted"])
        it.setForeground(1, muted)
        it.setForeground(2, QColor(self.win.tokens["accent"]))
        if accent:
            it.setForeground(0, QColor(self.win.tokens["accent"]))
        self.tree.addTopLevelItem(it)
        return it

    def populate(self, text):
        self.tree.clear()
        q = text.strip()
        reg = self.win.commands
        if q.startswith(">"):
            q = q[1:].strip()
            if q:
                self._add(f"Executar  ›  {q}", "linha de comando", "↵", q, accent=True)
        elif q:
            try:
                first = tokenize(split_commands(q)[0])[0] if split_commands(q) else ""
            except ValueError:
                first = ""
            if first in reg and (" " in q or ";" in q):
                self._add(f"Executar  ›  {q}", reg.get(first).title, "↵", q, accent=True)
            if "tesouro" in q.lower():
                self._add("✦ O tesouro está à vista de todos: keymap.conf", "texto puro, poder total",
                          "↵", "config-open keymap", accent=True)
        scored = []
        for c in reg.all():
            s = fuzzy(q, f"{c.title} {c.id} {c.category}") if q else 0
            if s is not None:
                scored.append((s, c))
        if q:
            scored.sort(key=lambda x: -x[0])
        for _, c in scored[:80]:
            keys = self.win.keys_for(c.id)
            needs = "<" in c.args
            label = c.title if c.title.lower().startswith(c.category.lower()) else f"{c.category}  ·  {c.title}"
            self._add(label, c.usage(), keys[0] if keys else "",
                      None if needs else c.id, cmd_id=c.id)
        if self.tree.topLevelItemCount():
            self.tree.setCurrentItem(self.tree.topLevelItem(0))

    def accept_current(self):
        it = self.tree.currentItem()
        if not it:
            if self.edit.text().strip():
                line = self.edit.text().strip().lstrip(">").strip()
                self.done(0)
                self.win.run_command(line)
            return
        line = it.data(0, Qt.UserRole)
        if line is None:  # precisa de argumentos: completa e espera
            self.edit.setText(it.data(0, Qt.UserRole + 1) + " ")
            return
        self.done(0)
        self.win.run_command(line)
