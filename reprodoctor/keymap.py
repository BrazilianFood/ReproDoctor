"""Mapa de teclas em texto puro — o tesouro escondido à vista de todos.

Inspirado no ``input.conf`` do mpv e nos keymaps do Vim: um arquivo que
qualquer pessoa abre no Bloco de Notas e transforma o programa.

    TECLA  <dois espaços ou TAB>  COMANDO [ARGS] [; OUTRO COMANDO ...]

A mesma tecla pode aparecer em várias linhas? Não: a última vence.
O mesmo comando pode ter quantas teclas você quiser. Sequências (acordes)
de até 4 teclas são aceitas: ``Ctrl+T, 3``.
"""

import os
import re

from PyQt5.QtGui import QKeySequence

from .paths import user_path

HEADER = """\
# ═══════════════════════════════════════════════════════════════════════
#  ReproDoctor · keymap.conf
# ═══════════════════════════════════════════════════════════════════════
#  TECLA  <2+ espaços ou TAB>  COMANDO [ARGUMENTOS] [; OUTRO COMANDO ...]
#
#  • Qualquer tecla pode executar qualquer comando, com quaisquer argumentos.
#  • Encadeie comandos com ';'  →  Ctrl+Alt+N   speed 1; volume 60; sleep 20
#  • Acordes de até 4 teclas    →  Ctrl+T, 3    sleep 30
#  • Linhas começando com # são comentários. Salve e use F5 (config-reload).
#  • Lista completa de comandos: Ctrl+K (paleta) ou docs/COMANDOS.md
#  • O que é cada coisa: Shift+F1 (dicionário) ou  dictionary <termo>
# ═══════════════════════════════════════════════════════════════════════
"""

DEFAULT_KEYMAP = """\
# ── Reprodução ─────────────────────────────────────────────
Space                    play-pause
K                        play-pause
Toggle Media Play/Pause  play-pause
Media Play               play-pause
Media Stop               stop
Media Next               next
Media Previous           prev
S                        stop
N                        next
P                        prev
Ctrl+R                   seek-to 0

# ── Navegação ──────────────────────────────────────────────
Left                     skip-back
Right                    skip-forward
J                        seek -10
L                        seek +10
Shift+Left               seek -5
Shift+Right              seek +5
Alt+Left                 seek -60
Alt+Right                seek +60
Home                     seek-to 0
1                        seek-to 10%
2                        seek-to 20%
3                        seek-to 30%
4                        seek-to 40%
5                        seek-to 50%
6                        seek-to 60%
7                        seek-to 70%
8                        seek-to 80%
9                        seek-to 90%
Ctrl+G                   goto-time
Ctrl+Left                chapter-prev
Ctrl+Right               chapter-next
PgUp                     chapter-prev
PgDown                   chapter-next

# ── Velocidade (padrão 1×) ─────────────────────────────────
[                        speed-step -1
]                        speed-step +1
{                        speed-mul 0.5
}                        speed-mul 2
Backspace                speed-reset
Alt+1                    speed 0.5
Alt+2                    speed 0.75
Alt+3                    speed 1
Alt+4                    speed 1.25
Alt+5                    speed 1.5
Alt+6                    speed 2
Ctrl+Shift+S             speed-cycle 0.5 0.75 1 1.5 2

# ── Volume ─────────────────────────────────────────────────
Up                       volume-step +1
Down                     volume-step -1
M                        mute

# ── Timer de suspensão ─────────────────────────────────────
T                        sleep-toggle
Shift+T                  sleep-extend 5
Ctrl+T, 1                sleep 15
Ctrl+T, 3                sleep 30
Ctrl+T, 4                sleep 45
Ctrl+T, 6                sleep 60
Ctrl+T, 9                sleep 90
Ctrl+T, F                sleep-end-track
Ctrl+T, C                sleep-end-chapter
Ctrl+T, 0                sleep-off

# ── Marcadores, repetição ──────────────────────────────────
B                        bookmark-add
Shift+B                  bookmark-next
Alt+B                    bookmark-prev
Shift+L                  ab-loop
R                        repeat cycle
Shift+R                  shuffle

# ── Arquivos e fila ────────────────────────────────────────
Ctrl+O                   open-files
Ctrl+Shift+O             open-folder
Ctrl+U                   open-url
Ctrl+S                   playlist-save
Ctrl+L                   playlist-load
Del                      playlist-remove
Ctrl+Shift+Del           playlist-clear
Ctrl+E                   reveal-in-folder
Ctrl+Shift+C             copy-timestamp
Ctrl+Q                   quit

# ── Interface ──────────────────────────────────────────────
Ctrl+K                   palette
Ctrl+Shift+P             palette
F1                       help-keys
Shift+F1                 dictionary
F                        fullscreen
F11                      fullscreen
Esc                      fullscreen-exit
F8                       mini-toggle
F9                       sidebar-toggle
F10                      menubar-toggle
Ctrl+Shift+T             on-top-toggle
Ctrl+,                   preferences
Ctrl+Shift+K             keymap-editor
Ctrl+Alt+T               theme-cycle
Ctrl+=                   ui-zoom +0.1
Ctrl+-                   ui-zoom -0.1
Ctrl+0                   ui-zoom 1
F5                       config-reload
I                        info

# ── Vídeo e faixas (motor VLC) ─────────────────────────────
Ctrl+P                   snapshot
V                        sub-cycle
Shift+A                  audio-cycle
Z                        sub-delay -100
X                        sub-delay +100
Ctrl+Z                   audio-delay -50
Ctrl+X                   audio-delay +50
A                        aspect-cycle

# ── Macros: exemplos para inspirar ─────────────────────────
Ctrl+Alt+N               speed 0.75; volume 50; sleep 20; osd "Modo noite"
Ctrl+Alt+F               speed 1.5; osd "Modo foco"
"""


def normalize_key(key):
    key = re.sub(r"(?<=[^+\s]),(?=\S)", ", ", key.strip())
    seq = QKeySequence(key, QKeySequence.PortableText)
    text = seq.toString(QKeySequence.PortableText)
    return text or key


def display_key(key):
    seq = QKeySequence(key, QKeySequence.PortableText)
    return seq.toString(QKeySequence.NativeText) or key


def parse(text):
    entries = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"\s{2,}|\t+", line, maxsplit=1)
        if len(parts) < 2:
            parts = line.split(None, 1)
        if len(parts) < 2:
            continue
        entries.append((normalize_key(parts[0]), parts[1].strip()))
    return entries


def serialize(entries):
    width = max([len(k) for k, _ in entries] + [20]) + 3
    return "".join(f"{k:<{width}}{c}\n" for k, c in entries)


def path():
    return user_path("keymap.conf")


def default_entries():
    return parse(DEFAULT_KEYMAP)


def load():
    p = path()
    if not os.path.exists(p):
        reset()
    try:
        with open(p, "r", encoding="utf-8-sig") as f:
            return parse(f.read())
    except OSError:
        return default_entries()


def save(entries):
    with open(path(), "w", encoding="utf-8") as f:
        f.write(HEADER + "\n" + serialize(entries))


def reset():
    with open(path(), "w", encoding="utf-8") as f:
        f.write(HEADER + "\n" + DEFAULT_KEYMAP)
