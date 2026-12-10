"""Preferências — tudo o que o settings.json guarda, com rosto humano."""

import json

from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (QCheckBox, QColorDialog, QComboBox, QDialog, QDialogButtonBox,
                             QDoubleSpinBox, QFontComboBox, QFormLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QSpinBox, QTabWidget, QVBoxLayout, QWidget)

from .. import theme
from ..paths import edit_text_file, open_in_explorer, user_dir, user_path


def _list(text, cast):
    out = []
    for t in text.replace(";", " ").replace(",", " ").split():
        try:
            out.append(cast(t))
        except ValueError:
            pass
    return out


class PreferencesDialog(QDialog):
    def __init__(self, window):
        super().__init__(window)
        self.win = window
        s = self.s = window.settings
        self.setWindowTitle("Preferências")
        self.resize(640, 560)
        root = QVBoxLayout(self)
        tabs = QTabWidget()
        root.addWidget(tabs, 1)

        def page(title):
            w = QWidget()
            f = QFormLayout(w)
            f.setContentsMargins(18, 18, 18, 18)
            f.setVerticalSpacing(11)
            f.setHorizontalSpacing(16)
            tabs.addTab(w, title)
            return f

        def spin(lo, hi, val, suffix="", dec=None, step=None):
            b = QDoubleSpinBox() if dec is not None else QSpinBox()
            if dec is not None:
                b.setDecimals(dec)
            b.setRange(lo, hi)
            if step:
                b.setSingleStep(step)
            b.setValue(val)
            if suffix:
                b.setSuffix(suffix)
            return b

        def check(text, val):
            c = QCheckBox(text)
            c.setChecked(bool(val))
            return c

        # ── Reprodução ──────────────────────────────────────────────
        f = page("Reprodução")
        self.default_speed = spin(0.25, 4.0, s["default_speed"], " ×", 2, 0.05)
        f.addRow("Velocidade padrão", self.default_speed)
        self.speed_step = spin(0.01, 1.0, s["speed_step"], " ×", 2, 0.01)
        f.addRow("Passo de velocidade", self.speed_step)
        self.speed_presets = QLineEdit(" ".join(str(v) for v in s["speed_presets"]))
        f.addRow("Velocidades rápidas", self.speed_presets)
        self.remember_speed = check("Lembrar a velocidade de cada arquivo", s["remember_speed_per_file"])
        f.addRow(self.remember_speed)
        self.skip_back = spin(1, 900, s["skip_back"], " s")
        self.skip_fwd = spin(1, 900, s["skip_forward"], " s")
        row = QHBoxLayout()
        row.addWidget(QLabel("voltar"))
        row.addWidget(self.skip_back)
        row.addSpacing(12)
        row.addWidget(QLabel("avançar"))
        row.addWidget(self.skip_fwd)
        row.addStretch(1)
        f.addRow("Saltos", row)
        self.volume_step = spin(1, 50, s["volume_step"], " %")
        f.addRow("Passo de volume", self.volume_step)
        self.resume = check("Retomar cada arquivo de onde parou", s["resume"])
        f.addRow(self.resume)
        self.engine = QComboBox()
        for label, key in (("Automático (VLC se instalado)", "auto"), ("VLC / libVLC", "vlc"),
                           ("Windows Media Foundation", "qt")):
            self.engine.addItem(label, key)
        self.engine.setCurrentIndex(max(0, self.engine.findData(s["engine"])))
        f.addRow("Motor de reprodução", self.engine)
        f.addRow("", self._muted(f"Em uso: {window.engine.name}. A troca vale ao reiniciar."))

        # ── Timer ───────────────────────────────────────────────────
        f = page("Timer de suspensão")
        self.sleep_presets = QLineEdit(" ".join(str(v) for v in s["sleep_presets"]))
        f.addRow("Durações rápidas (min)", self.sleep_presets)
        self.fade = check("Diminuir o volume gradualmente antes de pausar", s["sleep_fade"])
        f.addRow(self.fade)
        self.fade_s = spin(3, 600, s["sleep_fade_seconds"], " s")
        f.addRow("Duração do fade", self.fade_s)
        self.count_paused = check("Contar o tempo mesmo com a reprodução pausada", s["sleep_counts_while_paused"])
        f.addRow(self.count_paused)

        # ── Aparência ───────────────────────────────────────────────
        f = page("Aparência")
        self.theme = QComboBox()
        for name in theme.available():
            self.theme.addItem(name)
        self.theme.setCurrentText(s["theme"])
        f.addRow("Tema", self.theme)
        self.accent = s.get("accent", "")
        self.accent_btn = QPushButton()
        self.accent_btn.clicked.connect(self._pick_accent)
        reset = QPushButton("Cor do tema")
        reset.clicked.connect(lambda: self._set_accent(""))
        row = QHBoxLayout()
        row.addWidget(self.accent_btn)
        row.addWidget(reset)
        row.addStretch(1)
        f.addRow("Cor de destaque", row)
        self._set_accent(self.accent)
        self.scale = spin(0.7, 2.0, s["ui_scale"], " ×", 2, 0.05)
        f.addRow("Escala da interface", self.scale)
        self.font = QFontComboBox()
        if s.get("font_family"):
            self.font.setCurrentText(s["font_family"].split(",")[0])
        self.font_custom = check("Usar esta fonte na interface", bool(s.get("font_family")))
        f.addRow("Fonte", self.font)
        f.addRow(self.font_custom)
        self.display = QFontComboBox()
        self.display.setCurrentText((s.get("display_font") or "Georgia").split(",")[0])
        f.addRow("Fonte dos títulos", self.display)
        self.osd = check("Mostrar mensagens flutuantes (OSD)", s["osd"])
        f.addRow(self.osd)
        self.osd_ms = spin(400, 8000, s["osd_ms"], " ms")
        f.addRow("Duração do OSD", self.osd_ms)
        row = QHBoxLayout()
        for text, fn in (("Exportar tema atual", self._export),
                         ("Pasta de temas", lambda: open_in_explorer(theme.themes_dir())),
                         ("Editar user.qss", lambda: edit_text_file(theme.user_qss_path()))):
            b = QPushButton(text)
            b.clicked.connect(fn)
            row.addWidget(b)
        row.addStretch(1)
        f.addRow(row)

        # ── Sistema ─────────────────────────────────────────────────
        f = page("Sistema")
        self.tray = check("Ícone na bandeja do sistema", s["tray"])
        self.close_tray = check("Fechar a janela mantém o ReproDoctor na bandeja", s["close_to_tray"])
        self.single = check("Instância única (arquivos abertos vão para a janela existente)", s["single_instance"])
        self.plugins = check("Carregar plugins", s["plugins_enabled"])
        for c in (self.tray, self.close_tray, self.single, self.plugins):
            f.addRow(c)
        f.addRow("Pasta do usuário", self._muted(user_dir()))
        row = QHBoxLayout()
        for text, fn in (("Abrir pasta", lambda: open_in_explorer(user_dir())),
                         ("Editar settings.json", lambda: (self.win.settings.save(), edit_text_file(user_path("settings.json")))),
                         ("Plugins", lambda: self.win.run_command("config-open plugins"))):
            b = QPushButton(text)
            b.clicked.connect(fn)
            row.addWidget(b)
        row.addStretch(1)
        f.addRow(row)
        report = getattr(window, "plugin_report", [])
        f.addRow("Plugins carregados", self._muted(
            ", ".join(f"{n}{'' if ok else ' (erro)'}" for n, ok, _ in report) or "nenhum"))

        bb = QDialogButtonBox()
        ok = bb.addButton("Aplicar", QDialogButtonBox.AcceptRole)
        ok.setObjectName("Primary")
        bb.addButton("Cancelar", QDialogButtonBox.RejectRole)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        root.addWidget(bb)

    def _muted(self, text):
        lab = QLabel(text)
        lab.setObjectName("Muted")
        lab.setWordWrap(True)
        return lab

    def _set_accent(self, hex_color):
        self.accent = hex_color
        shown = hex_color or theme.available().get(self.theme.currentText(), {}).get("accent", "#d9a85b")
        self.accent_btn.setText(("  " + shown) if hex_color else "  automática")
        self.accent_btn.setStyleSheet(f"QPushButton {{ border-left: 18px solid {shown}; }}")

    def _pick_accent(self):
        c = QColorDialog.getColor(QColor(self.accent or "#d9a85b"), self, "Cor de destaque")
        if c.isValid():
            self._set_accent(c.name())

    def _export(self):
        path = theme.export(self.win.tokens)
        open_in_explorer(path)

    def apply(self):
        s = self.s
        s["default_speed"] = round(self.default_speed.value(), 2)
        s["speed_step"] = round(self.speed_step.value(), 2)
        s["speed_presets"] = _list(self.speed_presets.text(), float) or s["speed_presets"]
        s["remember_speed_per_file"] = self.remember_speed.isChecked()
        s["skip_back"] = self.skip_back.value()
        s["skip_forward"] = self.skip_fwd.value()
        s["volume_step"] = self.volume_step.value()
        s["resume"] = self.resume.isChecked()
        s["engine"] = self.engine.currentData()
        s["sleep_presets"] = _list(self.sleep_presets.text(), int) or s["sleep_presets"]
        s["sleep_fade"] = self.fade.isChecked()
        s["sleep_fade_seconds"] = self.fade_s.value()
        s["sleep_counts_while_paused"] = self.count_paused.isChecked()
        s["theme"] = self.theme.currentText()
        s["accent"] = self.accent
        s["ui_scale"] = round(self.scale.value(), 2)
        s["font_family"] = self.font.currentFont().family() if self.font_custom.isChecked() else ""
        disp = self.display.currentFont().family()
        s["display_font"] = "" if disp == "Georgia" else disp
        s["osd"] = self.osd.isChecked()
        s["osd_ms"] = self.osd_ms.value()
        s["tray"] = self.tray.isChecked()
        s["close_to_tray"] = self.close_tray.isChecked()
        s["single_instance"] = self.single.isChecked()
        s["plugins_enabled"] = self.plugins.isChecked()
        json.dumps(dict(s))  # garante que tudo é serializável
