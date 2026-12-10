"""Onde as coisas moram.

Por padrão, tudo o que é do usuário fica em ``%APPDATA%\\ReproDoctor``.
Modo portátil: crie um arquivo ``portable.txt`` ao lado do ``main.py`` e tudo
passa a morar em ``./userdata``. A variável ``REPRODOCTOR_HOME`` vence ambos.
"""

import os
import sys


def app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def user_dir():
    home = os.environ.get("REPRODOCTOR_HOME")
    if not home:
        if os.path.exists(os.path.join(app_dir(), "portable.txt")):
            home = os.path.join(app_dir(), "userdata")
        else:
            base = os.environ.get("APPDATA") or os.path.join(os.path.expanduser("~"), ".config")
            home = os.path.join(base, "ReproDoctor")
    os.makedirs(home, exist_ok=True)
    return home


def user_path(*parts, mkdir=False):
    p = os.path.join(user_dir(), *parts)
    if mkdir:
        os.makedirs(p, exist_ok=True)
    return p


def open_in_explorer(path):
    """Abre uma pasta (ou revela um arquivo) no gerenciador de arquivos."""
    import subprocess
    if sys.platform == "win32":
        if os.path.isfile(path):
            subprocess.Popen(["explorer", "/select,", os.path.normpath(path)])
        else:
            os.startfile(path)  # noqa: S606 - caminho local do próprio usuário
    elif sys.platform == "darwin":
        subprocess.Popen(["open", "-R" if os.path.isfile(path) else "", path])
    else:
        subprocess.Popen(["xdg-open", path if os.path.isdir(path) else os.path.dirname(path)])


def edit_text_file(path):
    """Abre um arquivo de configuração num editor de texto."""
    import subprocess
    if sys.platform == "win32":
        subprocess.Popen(["notepad.exe", path])
    elif sys.platform == "darwin":
        subprocess.Popen(["open", "-t", path])
    else:
        subprocess.Popen(["xdg-open", path])
