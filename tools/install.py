"""Instala o ReproDoctor para o usuário atual (sem administrador).

    python tools/install.py               instala dist/ReproDoctor e cria atalhos
    python tools/install.py --no-desktop  sem atalho na Área de Trabalho
    python tools/install.py --uninstall   remove programa e atalhos (mantém suas configurações)

Destino: %LOCALAPPDATA%\\Programs\\ReproDoctor
Atalhos: Menu Iniciar (aparece na busca do Windows) e Área de Trabalho.
Suas preferências ficam em %APPDATA%\\ReproDoctor e nunca são apagadas aqui.
"""

import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Programs", "ReproDoctor")
START = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows", "Start Menu", "Programs")


def desktop_dir():
    ps = "[Environment]::GetFolderPath('Desktop')"
    try:
        return subprocess.check_output(["powershell", "-NoProfile", "-Command", ps], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return os.path.join(os.path.expanduser("~"), "Desktop")


def make_shortcut(lnk, target, icon, description):
    ps = (
        "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:RD_LNK);"
        "$s.TargetPath=$env:RD_TARGET;$s.WorkingDirectory=$env:RD_DIR;"
        "$s.IconLocation=$env:RD_ICON+',0';$s.Description=$env:RD_DESC;$s.Save()"
    )
    env = dict(os.environ, RD_LNK=lnk, RD_TARGET=target, RD_DIR=os.path.dirname(target), RD_ICON=icon,
               RD_DESC=description)
    subprocess.check_call(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps], env=env)


def install(desktop=True):
    src = os.path.join(ROOT, "dist", "ReproDoctor")
    if not os.path.isfile(os.path.join(src, "ReproDoctor.exe")):
        sys.exit("Gere o executável antes: python tools/build_exe.py")
    if os.path.isdir(TARGET):
        shutil.rmtree(TARGET)
    shutil.copytree(src, TARGET)
    exe = os.path.join(TARGET, "ReproDoctor.exe")
    desc = "ReproDoctor — reprodutor de áudio, vídeo e audiolivros"
    links = [os.path.join(START, "ReproDoctor.lnk")]
    if desktop:
        links.append(os.path.join(desktop_dir(), "ReproDoctor.lnk"))
    for lnk in links:
        make_shortcut(lnk, exe, exe, desc)
        print("Atalho:", lnk)
    print("Instalado em:", TARGET)


def uninstall():
    for lnk in (os.path.join(START, "ReproDoctor.lnk"), os.path.join(desktop_dir(), "ReproDoctor.lnk")):
        if os.path.exists(lnk):
            os.remove(lnk)
            print("Removido:", lnk)
    if os.path.isdir(TARGET):
        shutil.rmtree(TARGET)
        print("Removido:", TARGET)


if __name__ == "__main__":
    if sys.platform != "win32":
        sys.exit("Este instalador é para Windows.")
    if "--uninstall" in sys.argv:
        uninstall()
    else:
        install(desktop="--no-desktop" not in sys.argv)
