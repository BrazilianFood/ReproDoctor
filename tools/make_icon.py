"""Gera assets/reprodoctor.ico (16–256 px) e assets/reprodoctor.png a partir da marca.

A marca é desenhada em código (reprodoctor/icons.py: brand_mark), então o ícone
do executável, da janela e da bandeja são sempre o mesmo desenho.

    python tools/make_icon.py
"""

import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtCore import QBuffer, QByteArray, QIODevice, Qt  # noqa: E402
from PyQt5.QtWidgets import QApplication  # noqa: E402

SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)


def png_bytes(pixmap):
    ba = QByteArray()
    buf = QBuffer(ba)
    buf.open(QIODevice.WriteOnly)
    pixmap.save(buf, "PNG")
    return bytes(ba)


def write_ico(path, images):
    """ICO com entradas PNG (aceito pelo Windows desde o Vista)."""
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = 6 + 16 * len(images)
    entries, blobs = b"", b""
    for size, data in images:
        dim = 0 if size >= 256 else size
        entries += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
        blobs += data
    with open(path, "wb") as f:
        f.write(header + entries + blobs)


def main():
    app = QApplication(sys.argv)  # noqa: F841
    from reprodoctor.icons import brand_mark
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    big = brand_mark(512)
    images = []
    for s in SIZES:
        # tamanhos pequenos desenhados direto (traços mais grossos), grandes reduzidos da arte em 512
        pm = brand_mark(s) if s < 48 else big.scaled(s, s, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        images.append((s, png_bytes(pm)))
    write_ico(os.path.join(ROOT, "assets", "reprodoctor.ico"), images)
    big.save(os.path.join(ROOT, "assets", "reprodoctor.png"))
    print("assets/reprodoctor.ico (" + ", ".join(map(str, SIZES)) + ") e assets/reprodoctor.png")


if __name__ == "__main__":
    main()
