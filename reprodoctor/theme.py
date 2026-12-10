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
    "Floresta": {"dark": True, "bg": "#0e1411", "surface": "#131b17", "surface2": "#1a241f",
                 "elevated": "#202c26", "border": "#2a3832", "text": "#e4efe8", "muted": "#87a092",
                 "accent": "#8fd19e", "on_accent": "#0b1a10", "danger": "#e88a7a", "accent2": "#c9e4a5",
                 "radius": 14, "display_font": "Palatino Linotype, Book Antiqua, Georgia, serif"},
}

# Aparências públicas: paletas abertas e consagradas, traduzidas para os tokens
# do ReproDoctor. Créditos e licenças em docs/TEMAS.md.
PUBLIC = {
    "Dracula": {"dark": True, "bg": "#21222c", "surface": "#282a36", "surface2": "#2f3241",
                "elevated": "#343746", "border": "#44475a", "text": "#f8f8f2", "muted": "#9aa3d0",
                "accent": "#bd93f9", "on_accent": "#21222c", "danger": "#ff5555", "accent2": "#ff79c6",
                "credit": "Zeno Rocha · draculatheme.com · MIT"},
    "Nord": {"dark": True, "bg": "#2e3440", "surface": "#3b4252", "surface2": "#434c5e",
             "elevated": "#4c566a", "border": "#4c566a", "text": "#eceff4", "muted": "#a7b0c2",
             "accent": "#88c0d0", "on_accent": "#2e3440", "danger": "#bf616a", "accent2": "#81a1c1",
             "credit": "Arctic Ice Studio & Sven Greb · nordtheme.com · MIT"},
    "Gruvbox": {"dark": True, "bg": "#1d2021", "surface": "#282828", "surface2": "#32302f",
                "elevated": "#3c3836", "border": "#504945", "text": "#ebdbb2", "muted": "#a89984",
                "accent": "#fabd2f", "on_accent": "#282828", "danger": "#fb4934", "accent2": "#fe8019",
                "credit": "Pavel Pertsev (morhetz) · github.com/morhetz/gruvbox · MIT"},
    "Solarized Escuro": {"dark": True, "bg": "#002b36", "surface": "#073642", "surface2": "#0b3f4c",
                         "elevated": "#0f4654", "border": "#1b5361", "text": "#93a1a1", "muted": "#6c8890",
                         "accent": "#268bd2", "on_accent": "#fdf6e3", "danger": "#dc322f", "accent2": "#2aa198",
                         "credit": "Ethan Schoonover · ethanschoonover.com/solarized · MIT"},
    "Solarized Claro": {"dark": False, "bg": "#eee8d5", "surface": "#fdf6e3", "surface2": "#f4eddb",
                        "elevated": "#fffbf0", "border": "#ddd6c1", "text": "#073642", "muted": "#657b83",
                        "accent": "#268bd2", "on_accent": "#fdf6e3", "danger": "#dc322f", "accent2": "#2aa198",
                        "credit": "Ethan Schoonover · ethanschoonover.com/solarized · MIT"},
    "Catppuccin Mocha": {"dark": True, "bg": "#181825", "surface": "#1e1e2e", "surface2": "#313244",
                         "elevated": "#313244", "border": "#45475a", "text": "#cdd6f4", "muted": "#a6adc8",
                         "accent": "#cba6f7", "on_accent": "#1e1e2e", "danger": "#f38ba8", "accent2": "#f5c2e7",
                         "credit": "Catppuccin · catppuccin.com · MIT"},
    "Catppuccin Latte": {"dark": False, "bg": "#e6e9ef", "surface": "#eff1f5", "surface2": "#dce0e8",
                         "elevated": "#ffffff", "border": "#ccd0da", "text": "#4c4f69", "muted": "#6c6f85",
                         "accent": "#8839ef", "on_accent": "#ffffff", "danger": "#d20f39", "accent2": "#ea76cb",
                         "credit": "Catppuccin · catppuccin.com · MIT"},
    "Tokyo Night": {"dark": True, "bg": "#16161e", "surface": "#1a1b26", "surface2": "#24283b",
                    "elevated": "#292e42", "border": "#2f3549", "text": "#c0caf5", "muted": "#9aa5ce",
                    "accent": "#7aa2f7", "on_accent": "#16161e", "danger": "#f7768e", "accent2": "#bb9af7",
                    "credit": "enkia · github.com/enkia/tokyo-night-vscode-theme · MIT"},
    "One Dark": {"dark": True, "bg": "#21252b", "surface": "#282c34", "surface2": "#2c313a",
                 "elevated": "#333842", "border": "#3e4451", "text": "#d7dae0", "muted": "#9da5b4",
                 "accent": "#61afef", "on_accent": "#1b1e24", "danger": "#e06c75", "accent2": "#c678dd",
                 "credit": "Atom (GitHub) · github.com/atom/one-dark-syntax · MIT"},
    "Rosé Pine": {"dark": True, "bg": "#191724", "surface": "#1f1d2e", "surface2": "#26233a",
                  "elevated": "#2a273f", "border": "#403d52", "text": "#e0def4", "muted": "#908caa",
                  "accent": "#ebbcba", "on_accent": "#191724", "danger": "#eb6f92", "accent2": "#c4a7e7",
                  "credit": "Rosé Pine · rosepinetheme.com · MIT"},
    "Everforest": {"dark": True, "bg": "#272e33", "surface": "#2d353b", "surface2": "#343f44",
                   "elevated": "#3d484d", "border": "#475258", "text": "#d3c6aa", "muted": "#9da9a0",
                   "accent": "#a7c080", "on_accent": "#272e33", "danger": "#e67e80", "accent2": "#83c092",
                   "credit": "sainnhe · github.com/sainnhe/everforest · MIT"},
}

FAMILY_OWN, FAMILY_PUBLIC, FAMILY_USER = "ReproDoctor", "Públicos", "Seus temas"


def _rgba(hex_color, alpha):
    c = QColor(hex_color)
    return f"rgba({c.red()},{c.green()},{c.blue()},{alpha})"


def themes_dir():
    return user_path("themes", mkdir=True)


def available():
    """Temas embutidos + os do usuário (um .json pode sobrescrever um embutido)."""
    out = {}
    for fam, group in ((FAMILY_OWN, BUILTIN), (FAMILY_PUBLIC, PUBLIC)):
        for k, v in group.items():
            t = dict(BASE)
            t.update(v)
            t["name"], t["family"] = k, fam
            out[k] = t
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
                    merged["family"] = FAMILY_USER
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
    # aparência avançada: o que o usuário define vence o tema
    if settings.get("accent2"):
        t["accent2"] = settings["accent2"]
    t.setdefault("accent2", "")
    if int(settings.get("radius", -1)) >= 0:
        t["radius"] = int(settings["radius"])
    for k in ("density", "icon_stroke", "backdrop", "backdrop_image", "backdrop_opacity", "backdrop_blur",
              "glow", "window_opacity", "seek_style", "seek_height", "cover_max", "title_scale"):
        t[k] = settings.get(k, t.get(k))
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
QListWidget::item { padding: ${item_pad}px 10px; border-radius: 8px; margin: ${item_gap}px 6px; color: $text; }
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

QPushButton { background: $surface2; border: 1px solid $border; border-radius: ${r_small}px; padding: ${btn_pad}px 15px; }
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
    density = {"compact": (4, 0, 4), "comfortable": (12, 2, 9)}.get(t.get("density"), (8, 1, 7))
    return QSS.substitute(
        t,
        item_pad=density[0], item_gap=density[1], btn_pad=density[2],
        r_small=max(0, min(int(t["radius"]) - 3, 14)),
        font_css=_css_stack(t["font"]), display_css=_css_stack(t["display_font"]),
        mono_css=_css_stack(t["mono_font"]),
        fs=round(9.5 * scale, 1), fs_display=round(21 * scale * float(t.get("title_scale") or 1), 1),
        fs_h2=round(14 * scale, 1),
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
            "on_accent", "danger", "accent2", "radius", "font", "display_font", "mono_font"]
    data = {"name": name, "extends": t["name"] if (t["name"] in BUILTIN or t["name"] in PUBLIC) else "Grafite"}
    data.update({k: t[k] for k in keys if k in t})
    path = os.path.join(themes_dir(), f"{name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path


# ---------------------------------------------------------------------------
#  Importadores de aparências públicas
#  base16/base24 (YAML) · VS Code (.json) · Windows Terminal (.json) · ReproDoctor (.json)
# ---------------------------------------------------------------------------

def _mix(a, b, f):
    ca, cb = QColor(a), QColor(b)
    return QColor(int(ca.red() + (cb.red() - ca.red()) * f), int(ca.green() + (cb.green() - ca.green()) * f),
                  int(ca.blue() + (cb.blue() - ca.blue()) * f)).name()


def _hex(v):
    if not isinstance(v, str):
        return None
    v = v.strip().strip('"').strip("'").lstrip("#")
    return "#" + v[:6].lower() if len(v) in (6, 8) and all(c in "0123456789abcdefABCDEF" for c in v) else None


def _is_dark(c):
    q = QColor(c)
    return (0.2126 * q.red() + 0.7152 * q.green() + 0.0722 * q.blue()) < 128


def _from_palette(name, bg, fg, accent, accent2=None, danger=None, muted=None, surface2=None,
                  elevated=None, border=None, on_accent=None, deeper=None):
    dark = _is_dark(bg)
    t = {"name": name, "dark": dark, "surface": bg,
         "bg": deeper or (QColor(bg).darker(118).name() if dark else QColor(bg).darker(104).name()),
         "surface2": surface2 or _mix(bg, fg, 0.07), "elevated": elevated or _mix(bg, fg, 0.11),
         "border": border or _mix(bg, fg, 0.17), "text": fg, "muted": muted or _mix(fg, bg, 0.42),
         "accent": accent, "accent2": accent2 or "", "danger": danger or "#e5675b"}
    t["on_accent"] = on_accent or ("#111111" if not _is_dark(accent) else "#ffffff")
    return t


def _parse_base16(text):
    import re
    pal = {k.lower(): v for k, v in re.findall(r"(base0[0-9A-Fa-f]|base1[0-7])\s*:\s*[\"']?#?([0-9a-fA-F]{6})", text)}
    m = re.search(r"^\s*(?:scheme|name)\s*:\s*[\"']?([^\"'\n]+)", text, re.M)
    if not {"base00", "base05", "base0d"} <= set(pal):
        return None
    c = {k: "#" + v.lower() for k, v in pal.items()}
    return _from_palette((m.group(1).strip() if m else "Base16"), c["base00"], c["base05"], c["base0d"],
                         c.get("base0e"), c.get("base08"), c.get("base04"), c.get("base01"), c.get("base02"),
                         c.get("base02"), c["base00"])


def _strip_jsonc(text):
    import re
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for line in text.splitlines():
        q = False
        for i, ch in enumerate(line):
            if ch == '"' and (i == 0 or line[i - 1] != "\\"):
                q = not q
            if not q and line[i:i + 2] == "//":
                line = line[:i]
                break
        out.append(line)
    return re.sub(r",(\s*[}\]])", r"\1", "\n".join(out))


def _parse_json_theme(data, fallback):
    if "colors" in data and isinstance(data["colors"], dict):       # VS Code
        c = {k: _hex(v) for k, v in data["colors"].items()}
        g = lambda *ks: next((c[k] for k in ks if c.get(k)), None)  # noqa: E731
        bg = g("editor.background", "sideBar.background")
        fg = g("editor.foreground", "foreground") or ("#d4d4d4" if (not bg or _is_dark(bg)) else "#333333")
        if not bg:
            return None
        return _from_palette(data.get("name") or fallback, bg, fg,
                             g("button.background", "focusBorder", "textLink.foreground", "activityBarBadge.background") or "#3794ff",
                             g("textLink.activeForeground", "terminal.ansiMagenta"),
                             g("errorForeground", "editorError.foreground"),
                             g("descriptionForeground", "editorLineNumber.foreground"),
                             g("list.hoverBackground", "editorWidget.background"),
                             g("menu.background", "editorWidget.background", "dropdown.background"),
                             g("panel.border", "editorGroup.border", "widget.border", "contrastBorder"),
                             g("button.foreground"),
                             g("sideBar.background", "activityBar.background", "titleBar.activeBackground"))
    if "background" in data and "foreground" in data:                # Windows Terminal / iTerm-like
        h = {k: _hex(v) for k, v in data.items() if isinstance(v, str)}
        return _from_palette(data.get("name") or fallback, h["background"], h["foreground"],
                             h.get("blue") or h.get("brightBlue") or "#3794ff",
                             h.get("purple") or h.get("brightPurple"), h.get("red"),
                             h.get("brightBlack"), border=h.get("selectionBackground"))
    if "accent" in data and "bg" in data:                             # já é ReproDoctor
        return dict(data, name=data.get("name") or fallback)
    return None


def import_file(path):
    """Converte um tema público num tema ReproDoctor e o grava em themes/. Retorna o nome."""
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read()
    fallback = os.path.splitext(os.path.basename(path))[0]
    t = None
    if path.lower().endswith((".yaml", ".yml")) or "base00" in text:
        t = _parse_base16(text)
    if t is None:
        try:
            data = json.loads(_strip_jsonc(text))
        except ValueError:
            data = None
        if isinstance(data, dict) and isinstance(data.get("schemes"), list) and data["schemes"]:
            data = data["schemes"][0]                                 # settings.json do Windows Terminal
        if isinstance(data, dict):
            t = _parse_json_theme(data, fallback)
    if t is None:
        raise ValueError("formato não reconhecido (aceito: base16 YAML, VS Code, Windows Terminal, ReproDoctor)")
    t["name"] = str(t["name"]).strip() or fallback
    t["imported_from"] = os.path.basename(path)
    out = os.path.join(themes_dir(), f"{t['name']}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(t, f, ensure_ascii=False, indent=2)
    return t["name"]
