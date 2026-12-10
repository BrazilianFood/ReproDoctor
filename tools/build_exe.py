"""Gera o executável Windows: dist/ReproDoctor/ReproDoctor.exe

    pip install pyinstaller
    python tools/build_exe.py            # pasta (abre rápido) — recomendado
    python tools/build_exe.py --onefile  # um único .exe (abre mais devagar)

Depois, para aparecer na busca do Windows e na Área de Trabalho:
    python tools/install.py
"""

import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from reprodoctor import __author__, __version__  # noqa: E402

VERSION_INFO = """# Gerado por tools/build_exe.py
VSVersionInfo(
  ffi=FixedFileInfo(filevers=({v}), prodvers=({v}), mask=0x3f, flags=0x0, OS=0x40004,
                    fileType=0x1, subtype=0x0, date=(0, 0)),
  kids=[
    StringFileInfo([StringTable('041604B0', [
      StringStruct('CompanyName', '{author}'),
      StringStruct('FileDescription', 'ReproDoctor — reprodutor de áudio, vídeo e audiolivros'),
      StringStruct('FileVersion', '{dotted}'),
      StringStruct('InternalName', 'ReproDoctor'),
      StringStruct('LegalCopyright', 'MIT · {author}'),
      StringStruct('OriginalFilename', 'ReproDoctor.exe'),
      StringStruct('ProductName', 'ReproDoctor'),
      StringStruct('ProductVersion', '{dotted}')])]),
    VarFileInfo([VarStruct('Translation', [1046, 1200])])
  ]
)
"""


def main():
    onefile = "--onefile" in sys.argv
    subprocess.check_call([sys.executable, os.path.join(ROOT, "tools", "make_icon.py")])
    subprocess.check_call([sys.executable, os.path.join(ROOT, "tools", "gen_docs.py")])
    parts = (__version__.split(".") + ["0"] * 4)[:4]
    build = os.path.join(ROOT, "build")
    os.makedirs(build, exist_ok=True)
    vfile = os.path.join(build, "version_info.txt")
    with open(vfile, "w", encoding="utf-8") as f:
        f.write(VERSION_INFO.format(v=", ".join(parts), dotted=".".join(parts), author=__author__))
    sep = os.pathsep
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--windowed",
           "--name", "ReproDoctor", "--icon", os.path.join(ROOT, "assets", "reprodoctor.ico"),
           "--version-file", vfile,
           "--add-data", f"{os.path.join(ROOT, 'docs')}{sep}docs",
           "--add-data", f"{os.path.join(ROOT, 'examples')}{sep}examples",
           "--add-data", f"{os.path.join(ROOT, 'assets')}{sep}assets",
           "--hidden-import", "PyQt5.QtMultimedia", "--hidden-import", "PyQt5.QtMultimediaWidgets",
           "--hidden-import", "PyQt5.QtNetwork", "--hidden-import", "vlc",
           "--distpath", os.path.join(ROOT, "dist"), "--workpath", build, "--specpath", build,
           "--onefile" if onefile else "--onedir", os.path.join(ROOT, "main.py")]
    subprocess.check_call(cmd, cwd=ROOT)
    out = os.path.join(ROOT, "dist", "ReproDoctor.exe" if onefile else os.path.join("ReproDoctor", "ReproDoctor.exe"))
    print("\nPronto:", out)
    if not onefile:
        for f in ("README.md", "LICENSE"):
            shutil.copy(os.path.join(ROOT, f), os.path.join(ROOT, "dist", "ReproDoctor", f))


if __name__ == "__main__":
    main()
