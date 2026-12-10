"""Temas como dados.

Um tema é um dicionário de *tokens* (cores, raio, fontes). O QSS da
aplicação inteira é gerado a partir deles. Para criar o seu:

  1. Comando ``theme-export`` (ou Preferências ▸ Aparência ▸ Exportar)
  2. Edite o .json gerado em ``%APPDATA%\\ReproDoctor\\themes``
  3. ``F5`` (config-reload) — pronto.

Ajustes finos que nenhum token cobre vão em ``user.qss``, aplicado por último.

As fontes padrão homenageiam um tesouro escondido à vista de todos:
Georgia, desenhada por Matthew Carter em 1993 para telas de baixa
resolução, presente em todo Windows desde então.
"""

import json
import os
from string import Template

from PyQt5.QtGui import QColor, QPalette

from .paths import user_path

BASE = {
    "radius": 12,
    "font": "Segoe UI Variable Text, Segoe UI, Inter, Helvetica Neue, Arial",
    "display_font": "Georgia, Cambria, Times New Roman, serif",
    "mono_font": "Cascadia Mono, Consolas, Menlo, monospace",
}

BUILTIN = {
    "Grafite": {"dark": True, "bg": "#101113", "surface": "#16171a", "surface2": "#1e1f23",
                "elevated": "#24262b", "border": "#2b2d33", "text": "#ece8e1", "muted": "#8f8a83",
                "accent": "#d9a85b", "on_accent": "#1a140b", "danger": "#e5675b"},
    "Meia-noite": {"dark": True, "bg": "#0a0f1d", "surface": "#0f1628", "surface2": "#151e35",
                   "elevated": "#1b2642", "border": "#24304d", "text": "#e6ecff", "muted": "#8592b5",
                   "accent": "#7cc4ff", "on_accent": "#06121f", "danger": "#ff7a8a"},
    "Marfim": {"dark": False, "bg": "#f4efe6", "surface": "#fbf8f2", "surface2": "#efe8dc",
               "elevated": "#ffffff", "border": "#ddd4c3", "text": "#26221c", "muted": "#7d7467",
               "accent": "#9b5c2e", "on_accent": "#ffffff", "danger": "#b33a2e"},
    "Sépia": {"dark": True, "bg": "#241c15", "surface": "#2c231a", "surface2": "#352a20",
              "elevated": "#3e3126", "border": "#4a3b2e", "text": "#f2e5cf", "muted": "#b39d80",
              "accent": "#e9a35c", "on_accent": "#24180c", "danger": "#f07b62"},
    "OLED": {"dark": True, "bg": "#000000", "surface": "#060606", "surface2": "#0e0e0e",
             "elevated": "#161616", "border": "#202020", "text": "#f3f3f3", "muted": "#8a8a8a",
             "accent": "#5eead4", "on_accent": "#00201b", "danger": "#ff6b6b"},
}


def _rgba(hex_color, alpha):
    c = QColor(hex_color)
    return f"rgba({c.red()},{c.green()},{c.blue()},{alpha})"


def themes_dir():
    return user_path("themes", mkdir=True)


def available():
    """Temas embutidos + os do usuário (um .json pode sobrescrever um embutido)."""
    out = {k: dict(BASE, **v, name=k) for k, v in BUILTIN.items()}
    try:
        for f in sorted(os.listdir(themes_dir())):
            if f.lower().endswith(".json"):
                try:
                    with open(os.path.join(themes_dir(), f), "r", encoding="utf-8") as fh:
                        data = json.load(fh)
                    name = data.get("name") or os.path.splitext(f)[0]
                    parent = out.get(data.get("extends", ""), out["Grafite"])
                    merged = dict(parent)
                    merged.update(data)
                    merged["name"] = name
                    out[name] = merged
                except (OSError, ValueError):
                    continue
    except OSError:
        pass
    return out


def resolve(settings):
    themes = available()
    t = dict(themes.get(settings.get("theme"), themes["Grafite"]))
    if settings.get("accent"):
        t["accent"] = settings["accent"]
    if settings.get("font_family"):
        t["font"] = settings["font_family"]
    if settings.get("display_font"):
        t["display_font"] = settings["display_font"]
    t["scale"] = float(settings.get("ui_scale", 1.0) or 1.0)
    return t


def first_family(stack):
    return stack.split(",")[0].strip()


QSS = Template("""
* { font-family: $font_css; font-size: ${fs}pt; }
QMainWindow, QDialog { background: $bg; }
QWidget { color: $text; }
QToolTip { background: $elevated; color: $text; border: 1px solid $border; border-radius: 7px; padding: 5px 9px; }

QMenuBar { background: $bg; color: $muted; padding: 3px 8px; }
QMenuBar::item { padding: 5px 11px; border-radius: 7px; background: transparent; }
QMenuBar::item:selected { background: $surface2; color: $text; }
QMenu { background: $elevated; border: 1px solid $border; border-radius: 12px; padding: 6px; }
QMenu::item { padding: 7px 28px 7px 28px; border-radius: 7px; }
QMenu::item:selected { background: $accent_soft; color: $text; }
QMenu::item:disabled { color: $muted; }
QMenu::separator { height: 1px; background: $border; margin: 5px 10px; }
QMenu::right-arrow { width: 8px; height: 8px; }

QStatusBar { background: $bg; color: $muted; }
QStatusBar::item { border: none; }
QSplitter::handle { background: $bg; }

#Sidebar { background: $surface; border: 1px solid $border; border-radius: ${r}px; }
#Transport { background: $bg; }
#SideHeader { color: $muted; }

QListWidget { background: transparent; border: none; outline: 0; }
QListWidget::item { padding: 8px 10px; border-radius: 8px; margin: 1px 6px; color: $text; }
QListWidget::item:hover { background: $surface2; }
QListWidget::item:selected { background: $accent_soft; color: $text; }

QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QKeySequenceEdit, QPlainTextEdit, QTextEdit, QFontComboBox {
    background: $surface2; border: 1px solid $border; border-radius: 8px; padding: 6px 9px;
    selection-background-color: $accent; selection-color: $on_accent; }
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QPlainTextEdit:focus { border-color: $accent; }
QLineEdit#Search { border-radius: 10px; padding: 7px 10px; background: $bg; }
QComboBox::drop-down { border: none; width: 22px; }
QComboBox QAbstractItemView { background: $elevated; border: 1px solid $border; selection-background-color: $accent_soft; outline: 0; }
QSpinBox::up-button, QSpinBox::down-button, QDoubleSpinBox::up-button, QDoubleSpinBox::down-button { width: 16px; border: none; }

QPushButton { background: $surface2; border: 1px solid $border; border-radius: 9px; padding: 7px 15px; }
QPushButton:hover { background: $elevated; border-color: $accent_dim; }
QPushButton:pressed { background: $accent_soft; }
QPushButton:disabled { color: $muted; }
QPushButton#Primary { background: $accent; color: $on_accent; border: 1px solid $accent; font-weight: 600; }
QPushButton#Primary:hover { background: $accent_hover; }
QPushButton#Chip { background: transparent; border: 1px solid $border; border-radius: 14px; padding: 5px 11px; min-width: 38px; }
QPushButton#Chip:hover { border-color: $accent; }
QPushButton#Chip:checked { background: $accent; color: $on_accent; border-color: $accent; font-weight: 600; }

QToolButton { background: transparent; border: none; border-radius: 9px; padding: 5px; }
QToolButton:hover { background: $surface2; }
QToolButton:checked { background: $accent_soft; }
QToolButton:disabled { color: $muted; }
QToolButton#Pill { background: $surface; border: 1px solid $border; border-radius: 16px; padding: 5px 13px 5px 10px; font-weight: 600; }
QToolButton#Pill:hover { border-color: $accent_dim; background: $surface2; }
QToolButton#Pill[active="true"] { border-color: $accent; color: $accent; }
QToolButton#Pill::menu-indicator { image: none; width: 0px; }
QToolButton#Segment { padding: 6px 12px; border-radius: 8px; color: $muted; font-weight: 600; }
QToolButton#Segment:checked { background: $surface2; color: $text; }
QToolButton#Segment:hover { color: $text; }

QSlider::groove:horizontal { height: 4px; background: $border; border-radius: 2px; }
QSlider::sub-page:horizontal { background: $accent; border-radius: 2px; }
QSlider::handle:horizontal { background: $text; width: 12px; height: 12px; margin: -4px 0; border-radius: 6px; }
QSlider::handle:horizontal:hover { background: $accent; }

QScrollBar:vertical { background: transparent; width: 10px; margin: 2px; }
QScrollBar::handle:vertical { background: $border; border-radius: 4px; min-height: 30px; }
QScrollBar::handle:vertical:hover { background: $muted; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 2px; }
QScrollBar::handle:horizontal { background: $border; border-radius: 4px; min-width: 30px; }
QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: none; }

QTabWidget::pane { border: 1px solid $border; border-radius: 12px; top: -1px; background: $surface; }
QTabBar::tab { background: transparent; color: $muted; padding: 9px 16px; border-bottom: 2px solid transparent; }
QTabBar::tab:selected { color: $text; border-bottom-color: $accent; }
QTabBar::tab:hover { color: $text; }

QHeaderView::section { background: $surface2; color: $muted; border: none; border-bottom: 1px solid $border; padding: 7px 9px; font-weight: 600; }
QTableWidget, QTreeWidget, QTableView { background: $surface; border: 1px solid $border; border-radius: 10px;
    gridline-color: $border; alternate-background-color: $surface2; selection-background-color: $accent_soft; selection-color: $text; outline: 0; }
QTableWidget::item, QTreeWidget::item { padding: 4px; }

QCheckBox { spacing: 9px; }
QCheckBox::indicator { width: 16px; height: 16px; border-radius: 5px; border: 1px solid $border; background: $surface2; }
QCheckBox::indicator:checked { background: $accent; border-color: $accent; }
QCheckBox::indicator:hover { border-color: $accent; }

QLabel#Muted { color: $muted; }
QLabel#Accent { color: $accent; }
QLabel#Display { font-family: $display_css; font-size: ${fs_display}pt; }
QLabel#H2 { font-family: $display_css; font-size: ${fs_h2}pt; }
QLabel#Mono, QPlainTextEdit#Mono { font-family: $mono_css; }
QLabel#Kbd { background: $surface2; border: 1px solid $border; border-bottom-width: 2px; border-radius: 5px; padding: 1px 6px; font-family: $mono_css; color: $text; }
QFrame#Card { background: $surface; border: 1px solid $border; border-radius: ${r}px; }
QFrame#Popover { background: $elevated; }
#Palette { background: $elevated; border: 1px solid $border; border-radius: 16px; }
#Palette QLineEdit { background: transparent; border: none; border-bottom: 1px solid $border; border-radius: 0; padding: 12px 14px; font-size: ${fs_big}pt; }
""")


def _css_stack(stack):
    return ", ".join(f'"{f.strip()}"' for f in stack.split(",") if f.strip())


def build_qss(t):
    scale = t.get("scale", 1.0)
    acc = QColor(t["accent"])
    hover = acc.lighter(112) if t.get("dark", True) else acc.darker(110)
    return QSS.substitute(
        t,
        font_css=_css_stack(t["font"]), display_css=_css_stack(t["display_font"]),
        mono_css=_css_stack(t["mono_font"]),
        fs=round(9.5 * scale, 1), fs_display=round(21 * scale, 1), fs_h2=round(14 * scale, 1),
        fs_big=round(12 * scale, 1), r=int(t["radius"]),
        accent_soft=_rgba(t["accent"], 0.20), accent_dim=_rgba(t["accent"], 0.55),
        accent_hover=hover.name(),
    )


def build_palette(t):
    p = QPalette()
    c = QColor
    p.setColor(QPalette.Window, c(t["bg"]))
    p.setColor(QPalette.WindowText, c(t["text"]))
    p.setColor(QPalette.Base, c(t["surface"]))
    p.setColor(QPalette.AlternateBase, c(t["surface2"]))
    p.setColor(QPalette.ToolTipBase, c(t["elevated"]))
    p.setColor(QPalette.ToolTipText, c(t["text"]))
    p.setColor(QPalette.Text, c(t["text"]))
    p.setColor(QPalette.Button, c(t["surface2"]))
    p.setColor(QPalette.ButtonText, c(t["text"]))
    p.setColor(QPalette.BrightText, c(t["danger"]))
    p.setColor(QPalette.Highlight, c(t["accent"]))
    p.setColor(QPalette.HighlightedText, c(t["on_accent"]))
    p.setColor(QPalette.Link, c(t["accent"]))
    p.setColor(QPalette.PlaceholderText, c(t["muted"]))
    for role in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
        p.setColor(QPalette.Disabled, role, c(t["muted"]))
    return p


USER_QSS_TEMPLATE = """/* user.qss — aplicado por último, vence tudo.
   Referência: https://doc.qt.io/qt-5/stylesheet-reference.html
   Nomes úteis: #Sidebar #Transport #Pill #Segment #Chip #Primary #Palette #Card

   Exemplos (remova o comentário para ativar):

QToolButton#Pill { border-radius: 4px; }
QListWidget::item { padding: 12px; }
*/
"""


def user_qss_path():
    p = user_path("user.qss")
    if not os.path.exists(p):
        with open(p, "w", encoding="utf-8") as f:
            f.write(USER_QSS_TEMPLATE)
    return p


def apply(app, t):
    app.setPalette(build_palette(t))
    extra = ""
    try:
        with open(user_qss_path(), "r", encoding="utf-8") as f:
            extra = f.read()
    except OSError:
        pass
    app.setStyleSheet(build_qss(t) + "\n" + extra)


def export(t, name=None):
    name = name or f"{t['name']} (meu)"
    keys = ["dark", "bg", "surface", "surface2", "elevated", "border", "text", "muted", "accent",
            "on_accent", "danger", "radius", "font", "display_font", "mono_font"]
    data = {"name": name, "extends": t["name"] if t["name"] in BUILTIN else "Grafite"}
    data.update({k: t[k] for k in keys if k in t})
    path = os.path.join(themes_dir(), f"{name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path
