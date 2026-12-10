"""Ícones vetoriais desenhados em código (grade 24×24, traço 1,8).

Sem arquivos de imagem, sem emojis: cada ícone é um punhado de linhas
geométricas no espírito do Feather de Cole Bemis — nítidos em qualquer
escala e tingidos pela cor do tema. Adicionar um ícone = escrever uma função.
"""

import math
import weakref

from PyQt5.QtCore import QPointF, QRectF, Qt
from PyQt5.QtGui import QColor, QFont, QIcon, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

_COLORS = {"fg": "#ece8e1", "accent": "#d9a85b", "on_accent": "#1a140b", "muted": "#8f8a83"}
_TRACKED = weakref.WeakSet()
_STROKE = [1.8]


def set_colors(tokens):
    _COLORS.update(fg=tokens["text"], accent=tokens["accent"], on_accent=tokens["on_accent"],
                   muted=tokens["muted"])
    try:
        _STROKE[0] = min(3.0, max(1.0, float(tokens.get("icon_stroke") or 1.8)))
    except (TypeError, ValueError):
        _STROKE[0] = 1.8
    for w in list(_TRACKED):
        try:
            w.refresh_icon()
        except RuntimeError:
            pass


def color(role):
    return _COLORS.get(role, role)


def track(widget):
    _TRACKED.add(widget)


def _poly(*pts):
    return QPolygonF([QPointF(x, y) for x, y in pts])


def _text(p, rect, txt, size=6.4, bold=True):
    f = QFont("Segoe UI")
    f.setPixelSize(int(size * 10))
    f.setBold(bold)
    p.save()
    p.scale(0.1, 0.1)
    p.setFont(f)
    r = QRectF(rect[0] * 10, rect[1] * 10, rect[2] * 10, rect[3] * 10)
    p.drawText(r, Qt.AlignCenter, txt)
    p.restore()


def _arrow_arc(p, cx, cy, r, start, span, head_at_end=True):
    path = QPainterPath()
    rect = QRectF(cx - r, cy - r, 2 * r, 2 * r)
    path.arcMoveTo(rect, start)
    path.arcTo(rect, start, span)
    p.drawPath(path)
    ang = math.radians(start + (span if head_at_end else 0))
    x, y = cx + r * math.cos(ang), cy - r * math.sin(ang)
    d = 1 if span > 0 else -1
    tang = ang + d * math.pi / 2
    tx, ty = math.cos(tang), -math.sin(tang)
    nx, ny = math.cos(ang), -math.sin(ang)
    s = 2.6
    p.drawPolyline(_poly((x - tx * s + nx * s, y - ty * s + ny * s), (x, y),
                         (x - tx * s - nx * s, y - ty * s - ny * s)))


def _draw(p, name, arg):
    fill = p.pen().color()
    if name == "play":
        p.setBrush(fill)
        p.drawPolygon(_poly((8, 5.5), (19, 12), (8, 18.5)))
    elif name == "pause":
        p.setBrush(fill)
        p.setPen(Qt.NoPen)
        p.drawRoundedRect(QRectF(6.5, 5, 4, 14), 1.3, 1.3)
        p.drawRoundedRect(QRectF(13.5, 5, 4, 14), 1.3, 1.3)
    elif name == "stop":
        p.setBrush(fill)
        p.drawRoundedRect(QRectF(6.5, 6.5, 11, 11), 2, 2)
    elif name in ("prev", "next"):
        if name == "next":
            p.translate(24, 0)
            p.scale(-1, 1)
        p.setBrush(fill)
        p.drawRoundedRect(QRectF(5, 6, 2, 12), 0.8, 0.8)
        p.drawPolygon(_poly((19, 6.5), (9.5, 12), (19, 17.5)))
    elif name in ("back", "fwd"):
        if name == "back":
            _arrow_arc(p, 12, 12.5, 7.5, 60, 270, head_at_end=False)
        else:
            _arrow_arc(p, 12, 12.5, 7.5, 120, -270, head_at_end=False)
        _text(p, (5, 8.3, 14, 9), str(arg or ""), 6.0)
    elif name == "shuffle":
        path = QPainterPath(QPointF(4, 7.5))
        path.lineTo(7, 7.5)
        path.cubicTo(11, 7.5, 12, 16.5, 16.5, 16.5)
        path.lineTo(20, 16.5)
        path.moveTo(4, 16.5)
        path.lineTo(7, 16.5)
        path.cubicTo(11, 16.5, 12, 7.5, 16.5, 7.5)
        path.lineTo(20, 7.5)
        p.drawPath(path)
        p.drawPolyline(_poly((17.5, 5), (20, 7.5), (17.5, 10)))
        p.drawPolyline(_poly((17.5, 14), (20, 16.5), (17.5, 19)))
    elif name in ("repeat", "repeat-one"):
        path = QPainterPath(QPointF(4.5, 12))
        path.lineTo(4.5, 10)
        path.quadTo(4.5, 7, 7.5, 7)
        path.lineTo(19, 7)
        path.moveTo(19.5, 12)
        path.lineTo(19.5, 14)
        path.quadTo(19.5, 17, 16.5, 17)
        path.lineTo(5, 17)
        p.drawPath(path)
        p.drawPolyline(_poly((16.5, 4.5), (19, 7), (16.5, 9.5)))
        p.drawPolyline(_poly((7.5, 14.5), (5, 17), (7.5, 19.5)))
        if name == "repeat-one":
            _text(p, (8, 8, 8, 8), "1", 6.0)
    elif name.startswith("volume") or name == "mute":
        p.save()
        p.setBrush(fill)
        p.drawPolygon(_poly((3.5, 9.5), (7, 9.5), (11.5, 5.5), (11.5, 18.5), (7, 14.5), (3.5, 14.5)))
        p.restore()
        level = {"volume-0": 0, "volume-1": 1, "volume-2": 2, "volume": 2}.get(name, -1)
        if level >= 1:
            p.drawArc(QRectF(10.5, 8.5, 7, 7), -50 * 16, 100 * 16)
        if level >= 2:
            p.drawArc(QRectF(9.5, 5, 11, 14), -55 * 16, 110 * 16)
        if name == "mute":
            p.drawLine(QPointF(15.5, 9.5), QPointF(20.5, 14.5))
            p.drawLine(QPointF(20.5, 9.5), QPointF(15.5, 14.5))
    elif name == "moon":
        a = QPainterPath()
        a.addEllipse(QPointF(12, 12), 7.5, 7.5)
        b = QPainterPath()
        b.addEllipse(QPointF(16.5, 8), 6.5, 6.5)
        p.drawPath(a.subtracted(b))
    elif name == "gauge":
        p.drawArc(QRectF(4, 6, 16, 16), 200 * 16, -220 * 16)
        p.drawLine(QPointF(12, 14), QPointF(16, 9.5))
        p.setBrush(fill)
        p.drawEllipse(QPointF(12, 14), 1.4, 1.4)
    elif name == "list":
        for y in (7, 12, 17):
            p.drawLine(QPointF(9, y), QPointF(20, y))
            p.drawPoint(QPointF(4.8, y))
    elif name == "chapters":
        for i, y in enumerate((6.5, 12, 17.5)):
            p.drawLine(QPointF(4, y), QPointF(6, y))
            p.drawLine(QPointF(9, y), QPointF(20 - i * 3, y))
    elif name == "bookmark":
        p.drawPolygon(_poly((7, 4.5), (17, 4.5), (17, 19.5), (12, 15.5), (7, 19.5)))
    elif name == "expand":
        for (x, y, dx, dy) in ((4, 9, 0, -5), (20, 9, 0, -5), (4, 15, 0, 5), (20, 15, 0, 5)):
            sx = 5 if x == 4 else -5
            p.drawPolyline(_poly((x, y), (x, y + dy), (x + sx, y + dy)))
    elif name == "sidebar":
        p.drawRoundedRect(QRectF(3.5, 5, 17, 14), 2.5, 2.5)
        p.drawLine(QPointF(14.5, 5), QPointF(14.5, 19))
    elif name == "search":
        p.drawEllipse(QPointF(10.5, 10.5), 6, 6)
        p.drawLine(QPointF(15, 15), QPointF(20, 20))
    elif name == "sliders":
        for y, x in ((7, 9), (12, 15), (17, 7)):
            p.drawLine(QPointF(4, y), QPointF(20, y))
            p.save()
            p.setBrush(QColor(_COLORS["fg"]))
            p.drawEllipse(QPointF(x, y), 1.9, 1.9)
            p.restore()
    elif name == "keyboard":
        p.drawRoundedRect(QRectF(3, 6, 18, 12), 2.5, 2.5)
        for x in (7, 10, 13, 16):
            p.drawPoint(QPointF(x, 10))
        p.drawLine(QPointF(8, 14), QPointF(16, 14))
    elif name == "plus":
        p.drawLine(QPointF(12, 5), QPointF(12, 19))
        p.drawLine(QPointF(5, 12), QPointF(19, 12))
    elif name == "minus":
        p.drawLine(QPointF(5, 12), QPointF(19, 12))
    elif name == "folder":
        p.drawPolygon(_poly((3.5, 6.5), (9.5, 6.5), (11.5, 8.5), (20.5, 8.5), (20.5, 18), (3.5, 18)))
    elif name == "trash":
        p.drawLine(QPointF(4.5, 7), QPointF(19.5, 7))
        p.drawPolyline(_poly((9.5, 7), (9.5, 4.5), (14.5, 4.5), (14.5, 7)))
        p.drawPolyline(_poly((6.5, 7), (7.5, 19.5), (16.5, 19.5), (17.5, 7)))
    elif name in ("up", "down"):
        if name == "down":
            p.translate(0, 24)
            p.scale(1, -1)
        p.drawPolyline(_poly((6, 14.5), (12, 8.5), (18, 14.5)))
    elif name == "x":
        p.drawLine(QPointF(6, 6), QPointF(18, 18))
        p.drawLine(QPointF(18, 6), QPointF(6, 18))
    elif name == "check":
        p.drawPolyline(_poly((5, 12.5), (10, 17), (19, 7)))
    elif name == "command":
        p.drawPolyline(_poly((5, 7), (10, 12), (5, 17)))
        p.drawLine(QPointF(12, 17), QPointF(19, 17))
    elif name == "pip":
        p.drawRoundedRect(QRectF(3, 5, 18, 14), 2.5, 2.5)
        p.save()
        p.setBrush(fill)
        p.drawRoundedRect(QRectF(12, 11.5, 6.5, 5), 1, 1)
        p.restore()
    elif name == "pin":
        p.drawPolygon(_poly((9, 4), (15, 4), (14, 10), (17, 13), (7, 13), (10, 10)))
        p.drawLine(QPointF(12, 13), QPointF(12, 20))
    elif name == "link":
        p.drawRoundedRect(QRectF(3.5, 9, 9, 6), 3, 3)
        p.drawRoundedRect(QRectF(11.5, 9, 9, 6), 3, 3)
    elif name == "save":
        p.drawLine(QPointF(12, 4), QPointF(12, 15))
        p.drawPolyline(_poly((7.5, 10.5), (12, 15), (16.5, 10.5)))
        p.drawPolyline(_poly((4.5, 16), (4.5, 19.5), (19.5, 19.5), (19.5, 16)))
    elif name == "clock":
        p.drawEllipse(QPointF(12, 12), 8, 8)
        p.drawPolyline(_poly((12, 7.5), (12, 12), (15, 14)))
    elif name == "info":
        p.drawEllipse(QPointF(12, 12), 8, 8)
        p.drawLine(QPointF(12, 11), QPointF(12, 16))
        p.drawPoint(QPointF(12, 8))
    elif name == "droplet":
        path = QPainterPath(QPointF(12, 4))
        path.cubicTo(12, 4, 6, 11, 6, 14.5)
        path.cubicTo(6, 18, 8.7, 20, 12, 20)
        path.cubicTo(15.3, 20, 18, 18, 18, 14.5)
        path.cubicTo(18, 11, 12, 4, 12, 4)
        p.drawPath(path)
    elif name == "disc":
        p.drawEllipse(QPointF(12, 12), 8.5, 8.5)
        p.drawArc(QRectF(6.5, 6.5, 11, 11), 100 * 16, 70 * 16)
        p.save()
        p.setBrush(fill)
        p.drawEllipse(QPointF(12, 12), 2.2, 2.2)
        p.restore()
    elif name == "ab":
        _text(p, (2, 5, 20, 14), "A·B", 7.0)
    elif name == "logo":
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(_COLORS["accent"]))
        p.drawEllipse(QPointF(12, 12), 10.5, 10.5)
        p.setBrush(QColor(_COLORS["on_accent"]))
        p.drawPolygon(_poly((9.6, 7.2), (17.2, 12), (9.6, 16.8)))
        pen = QPen(QColor(_COLORS["accent"]))
        pen.setWidthF(1.3)
        pen.setCapStyle(Qt.RoundCap)
        pen.setJoinStyle(Qt.RoundJoin)
        p.setPen(pen)
        p.drawPolyline(_poly((4, 12), (8, 12), (9.2, 9.6), (10.6, 14.6), (11.8, 12), (20, 12)))


def pixmap(name, size=20, role="fg", dpr=2.0):
    arg = None
    if ":" in name:
        name, arg = name.split(":", 1)
    pm = QPixmap(int(size * dpr), int(size * dpr))
    pm.setDevicePixelRatio(dpr)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setRenderHint(QPainter.TextAntialiasing)
    p.scale(size / 24.0, size / 24.0)
    pen = QPen(QColor(color(role)))
    pen.setWidthF(_STROKE[0])
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen)
    p.setBrush(Qt.NoBrush)
    _draw(p, name, arg)
    p.end()
    return pm


def icon(name, size=20, role="fg"):
    ic = QIcon()
    ic.addPixmap(pixmap(name, size, role), QIcon.Normal)
    ic.addPixmap(pixmap(name, size, "muted"), QIcon.Disabled)
    return ic


def brand_mark(size=256):
    """A marca do ReproDoctor (ícone do .exe, da janela e da bandeja).

    Cores fixas da marca, independentes do tema: um ladrilho de grafite com
    um disco de ouro velho, o triângulo de play e um pulso — o 'Doctor'.
    """
    from PyQt5.QtGui import QLinearGradient, QRadialGradient
    pm = QPixmap(size, size)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    s = size / 256.0
    p.scale(s, s)
    tile = QRectF(8, 8, 240, 240)
    g = QLinearGradient(0, 8, 0, 248)
    g.setColorAt(0, QColor("#2a2c31"))
    g.setColorAt(1, QColor("#0f1012"))
    p.setPen(QPen(QColor(255, 255, 255, 28), 2))
    p.setBrush(g)
    p.drawRoundedRect(tile, 54, 54)
    glow = QRadialGradient(QPointF(128, 120), 120)
    glow.setColorAt(0, QColor(217, 168, 91, 70))
    glow.setColorAt(1, QColor(217, 168, 91, 0))
    p.setPen(Qt.NoPen)
    p.setBrush(glow)
    p.drawRoundedRect(tile, 54, 54)
    disc = QLinearGradient(0, 52, 0, 204)
    disc.setColorAt(0, QColor("#f0c97f"))
    disc.setColorAt(1, QColor("#c38a3c"))
    p.setBrush(disc)
    p.drawEllipse(QPointF(128, 128), 76, 76)
    p.setBrush(QColor("#17130c"))
    p.drawPolygon(_poly((110, 92), (166, 128), (110, 164)))
    pulse = _poly((30, 196), (70, 196), (82, 176), (96, 214), (108, 196), (226, 196))
    w = 9 if size >= 48 else 14
    for color, width in (("#15161a", w + 8), ("#f0c97f", w)):   # contorno escuro separa o pulso do disco
        pen = QPen(QColor(color))
        pen.setWidthF(width)
        pen.setCapStyle(Qt.RoundCap)
        pen.setJoinStyle(Qt.RoundJoin)
        p.setPen(pen)
        p.drawPolyline(pulse)
    p.end()
    return pm


def app_icon():
    ic = QIcon()
    big = brand_mark(256)
    for s in (16, 24, 32, 48, 64, 128, 256):
        ic.addPixmap(big.scaled(s, s, Qt.KeepAspectRatio, Qt.SmoothTransformation))
    return ic
