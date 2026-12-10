"""Peças visuais do ReproDoctor, todas pintadas à mão e tingidas pelo tema."""

import os

from PyQt5.QtCore import (QEasingCurve, QPoint, QPointF, QPropertyAnimation, QRect, QRectF, QSize,
                          Qt, QTimer, pyqtSignal)
from PyQt5.QtGui import QColor, QLinearGradient, QPainter, QPainterPath, QPixmap, QRadialGradient
from PyQt5.QtWidgets import (QAbstractButton, QGridLayout, QHBoxLayout, QLabel, QPushButton,
                             QSizePolicy, QToolButton, QToolTip, QVBoxLayout, QWidget)

from .. import icons


def fmt_time(ms):
    s = int(max(0, ms or 0) // 1000)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def fmt_speed(v):
    txt = f"{v:.2f}".rstrip("0").rstrip(".") if abs(v * 100 - round(v * 100)) < 1e-6 else f"{v:.2f}"
    if "." not in txt:
        txt += ".0"
    return txt.replace(".", ",") + "×"


# ---------------------------------------------------------------------------
class IconButton(QToolButton):
    def __init__(self, icon_name, tip="", size=20, role="fg", checkable=False, parent=None):
        super().__init__(parent)
        self.icon_name = icon_name
        self.icon_px = size
        self.role = role
        self.setToolTip(tip)
        self.setCheckable(checkable)
        self.setFocusPolicy(Qt.NoFocus)
        self.setCursor(Qt.PointingHandCursor)
        self.setIconSize(QSize(size, size))
        icons.track(self)
        self.refresh_icon()

    def set_icon_name(self, name):
        if name != self.icon_name:
            self.icon_name = name
            self.refresh_icon()

    def refresh_icon(self):
        role = "accent" if (self.isCheckable() and self.isChecked()) else self.role
        self.setIcon(icons.icon(self.icon_name, self.icon_px, role))

    def nextCheckState(self):
        super().nextCheckState()
        self.refresh_icon()

    def setChecked(self, on):
        super().setChecked(on)
        self.refresh_icon()


class Pill(QToolButton):
    """Botão em cápsula com ícone + texto que abre um popover."""

    def __init__(self, icon_name, text="", tip="", parent=None):
        super().__init__(parent)
        self.setObjectName("Pill")
        self.icon_name = icon_name
        self.setText(text)
        self.setToolTip(tip)
        self.setFocusPolicy(Qt.NoFocus)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.setPopupMode(QToolButton.InstantPopup)
        self.setIconSize(QSize(16, 16))
        self._active = False
        icons.track(self)
        self.refresh_icon()

    def refresh_icon(self):
        self.setIcon(icons.icon(self.icon_name, 16, "accent" if self._active else "fg"))

    def set_active(self, on):
        if on != self._active:
            self._active = on
            self.setProperty("active", "true" if on else "false")
            self.style().unpolish(self)
            self.style().polish(self)
            self.refresh_icon()


class PlayButton(QAbstractButton):
    """O botão principal: um disco na cor de destaque."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.playing = False
        self.setFixedSize(48, 48)
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.NoFocus)
        self.setToolTip("Reproduzir / pausar")
        self._hover = False
        self.accent2 = ""
        icons.track(self)

    def refresh_icon(self):
        self.update()

    def set_playing(self, on):
        self.playing = on
        self.update()

    def enterEvent(self, e):
        self._hover = True
        self.update()

    def leaveEvent(self, e):
        self._hover = False
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        acc = QColor(icons.color("accent"))
        if self._hover:
            acc = acc.lighter(110)
        if self.isDown():
            acc = acc.darker(108)
        p.setPen(Qt.NoPen)
        glow = QColor(acc)
        glow.setAlpha(45 if self._hover else 28)
        p.setBrush(glow)
        p.drawEllipse(QRectF(0, 0, 48, 48))
        if self.accent2:
            g = QLinearGradient(4, 4, 44, 44)
            g.setColorAt(0, acc)
            g.setColorAt(1, QColor(self.accent2))
            p.setBrush(g)
        else:
            p.setBrush(acc)
        p.drawEllipse(QRectF(4, 4, 40, 40))
        pm = icons.pixmap("pause" if self.playing else "play", 22, "on_accent")
        dx = 0 if self.playing else 1.5
        p.drawPixmap(QPointF(13 + dx, 13), pm)
        p.end()


# ---------------------------------------------------------------------------
class SeekBar(QWidget):
    """Barra de progresso segmentada por capítulos, com prévia ao passar o mouse."""

    seekRequested = pyqtSignal(int)

    PAD = 7

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setFixedHeight(24)
        self.setCursor(Qt.PointingHandCursor)
        self.duration = 0
        self.position = 0
        self.chapters = []
        self.bookmarks = []
        self.ab = (None, None)
        self._hover = None
        self._drag = None
        self.c = {}
        self.accent2 = None
        self.segmented = True
        self.thickness = 4

    def set_colors(self, t):
        self.c = {"track": QColor(t["border"]), "accent": QColor(t["accent"]), "text": QColor(t["text"]),
                  "muted": QColor(t["muted"])}
        self.accent2 = QColor(t["accent2"]) if t.get("accent2") else None
        self.segmented = t.get("seek_style", "segments") != "continuous"
        self.thickness = max(2, min(10, int(t.get("seek_height") or 4)))
        self.update()

    def set_state(self, position=None, duration=None):
        if duration is not None:
            self.duration = max(0, int(duration))
        if position is not None:
            self.position = max(0, int(position))
        self.update()

    def is_dragging(self):
        return self._drag is not None

    def _x(self, ms):
        w = self.width() - 2 * self.PAD
        return self.PAD + (w * ms / self.duration if self.duration else 0)

    def _ms(self, x):
        w = max(1, self.width() - 2 * self.PAD)
        return int(min(1, max(0, (x - self.PAD) / w)) * self.duration)

    def _chapter_title(self, ms):
        title = None
        for start, t in self.chapters:
            if start <= ms:
                title = t
            else:
                break
        return title

    def paintEvent(self, e):
        if not self.c:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        active = self._hover is not None or self._drag is not None
        th = self.thickness + (2 if active else 0)
        y = self.height() / 2
        pos = self._drag if self._drag is not None else self.position
        dur = self.duration or 1
        cuts = [ms for ms, _ in self.chapters if 0 < ms < dur] if self.segmented else []
        bounds = [0] + cuts + [dur]
        if self.accent2 is not None:
            played = QLinearGradient(self.PAD, 0, self.width() - self.PAD, 0)
            played.setColorAt(0, self.c["accent"])
            played.setColorAt(1, self.accent2)
        else:
            played = QColor(self.c["accent"])
        hover_col = QColor(self.c["text"])
        hover_col.setAlpha(55)
        for a, b in zip(bounds, bounds[1:]):
            x1 = self._x(a) + (1.5 if a > 0 else 0)
            x2 = self._x(b) - (1.5 if b < dur else 0)
            if x2 <= x1:
                continue
            seg = QRectF(x1, y - th / 2, x2 - x1, th)
            p.setPen(Qt.NoPen)
            p.setBrush(self.c["track"])
            p.drawRoundedRect(seg, th / 2, th / 2)
            if self._hover is not None and self._drag is None:
                hx = min(x2, max(x1, self._x(self._hover)))
                if hx > x1:
                    p.setBrush(hover_col)
                    p.drawRoundedRect(QRectF(x1, y - th / 2, hx - x1, th), th / 2, th / 2)
            if self.duration and pos > a:
                px = min(x2, self._x(pos))
                if px > x1:
                    p.setBrush(played)
                    p.drawRoundedRect(QRectF(x1, y - th / 2, px - x1, th), th / 2, th / 2)
        a, b = self.ab
        if a is not None and self.duration:
            reg = QColor(self.c["accent"])
            reg.setAlpha(60)
            p.setBrush(reg)
            xb = self._x(b) if b is not None else self._x(a) + 2
            p.drawRoundedRect(QRectF(self._x(a), y - 8, max(2, xb - self._x(a)), 16), 3, 3)
        if self.bookmarks and self.duration:
            p.setBrush(self.c["accent"])
            for ms in self.bookmarks:
                p.drawEllipse(QPointF(self._x(ms), y - 8.5), 2, 2)
        if self.duration and active:
            p.setBrush(self.c["text"])
            p.drawEllipse(QPointF(self._x(pos), y), 6.5, 6.5)
        p.end()

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton and self.duration:
            self._drag = self._ms(e.x())
            self.update()

    def mouseMoveEvent(self, e):
        if not self.duration:
            return
        ms = self._ms(e.x())
        self._hover = ms
        if self._drag is not None:
            self._drag = ms
        title = self._chapter_title(ms)
        QToolTip.showText(self.mapToGlobal(QPoint(e.x() - 20, -46)),
                          fmt_time(ms) + (f"  ·  {title}" if title else ""), self)
        self.update()

    def mouseReleaseEvent(self, e):
        if self._drag is not None:
            ms = self._drag
            self._drag = None
            self.position = ms
            self.seekRequested.emit(ms)
            self.update()

    def leaveEvent(self, e):
        self._hover = None
        QToolTip.hideText()
        self.update()


# ---------------------------------------------------------------------------
class CoverArt(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.pix = None
        self.setMinimumSize(120, 120)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.c = {"surface2": QColor("#1e1f23"), "muted": QColor("#8f8a83")}
        self.logo = False
        self.max_side = 340

    def set_pixmap(self, pix, logo=False):
        self.pix = pix if pix is not None and not pix.isNull() else None
        self.logo = logo
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        side = int(min(self.width(), self.height(), self.max_side)) - 16
        if side < 40:
            return
        x = (self.width() - side) / 2
        y = (self.height() - side) / 2
        r = QRectF(x, y, side, side)
        radius = side * 0.06
        if self.logo:
            pm = icons.pixmap("logo", int(side * 0.62))
            p.drawPixmap(QPointF(x + side * 0.19, y + side * 0.19), pm)
            return
        for i in range(10, 0, -1):  # sombra suave
            sc = QColor(0, 0, 0, int(9 + (10 - i) * 1.5))
            p.setPen(Qt.NoPen)
            p.setBrush(sc)
            p.drawRoundedRect(r.adjusted(-i * 0.6, -i * 0.2 + 6, i * 0.6, i * 1.1 + 6), radius + i, radius + i)
        path = QPainterPath()
        path.addRoundedRect(r, radius, radius)
        p.setClipPath(path)
        if self.pix:
            pm = self.pix.scaled(side, side, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            p.drawPixmap(QPointF(x + (side - pm.width()) / 2, y + (side - pm.height()) / 2), pm)
        else:
            g = QLinearGradient(r.topLeft(), r.bottomRight())
            g.setColorAt(0, self.c["surface2"].lighter(125))
            g.setColorAt(1, self.c["surface2"])
            p.fillRect(r, g)
            note = icons.pixmap("disc", int(side * 0.42), "muted")
            p.drawPixmap(QPointF(x + side * 0.29, y + side * 0.29), note)
        p.end()


class Stage(QWidget):
    """Palco do 'tocando agora': capa, título em serifa e fundo atmosférico."""

    doubleClicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, False)
        self._src = None
        self._backdrop = None
        self.c = {}
        self.mode, self.opacity, self.blur, self.glow, self.radius = "cover", 0.55, 80, 34, 14
        self._wall_path, self._wall = "", None
        lay = QVBoxLayout(self)
        lay.setContentsMargins(40, 36, 40, 30)
        lay.setSpacing(6)
        self.cover = CoverArt()
        self.kicker = QLabel("")
        self.kicker.setObjectName("Accent")
        self.kicker.setAlignment(Qt.AlignCenter)
        self.title = QLabel("ReproDoctor")
        self.title.setObjectName("Display")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setWordWrap(True)
        self.sub = QLabel("")
        self.sub.setObjectName("Muted")
        self.sub.setAlignment(Qt.AlignCenter)
        self.sub.setWordWrap(True)
        self.chapter = QLabel("")
        self.chapter.setObjectName("Accent")
        self.chapter.setAlignment(Qt.AlignCenter)
        self.chapter.setWordWrap(True)
        self.hint = QLabel("")
        self.hint.setObjectName("Muted")
        self.hint.setAlignment(Qt.AlignCenter)
        self.hint.setWordWrap(True)
        lay.addWidget(self.cover, 1)
        lay.addSpacing(14)
        for w in (self.kicker, self.title, self.sub, self.chapter, self.hint):
            lay.addWidget(w)

    def set_colors(self, t):
        self.c = {k: QColor(t[k]) for k in ("bg", "surface", "surface2", "accent", "muted", "border")}
        self.cover.c = {"surface2": self.c["surface2"], "muted": self.c["muted"]}
        self.cover.max_side = max(120, int(t.get("cover_max") or 340))
        self.cover.update()
        self.mode = t.get("backdrop") or "cover"
        self.opacity = min(1.0, max(0.0, float(t.get("backdrop_opacity", 0.55))))
        self.blur = min(100, max(0, int(t.get("backdrop_blur", 80))))
        self.glow = min(120, max(0, int(t.get("glow", 34))))
        self.radius = int(t.get("radius", 12)) + 2
        img = t.get("backdrop_image") or ""
        if img != self._wall_path:
            self._wall_path = img
            self._wall = QPixmap(img) if img and os.path.isfile(img) else None
        self._backdrop = None
        self.update()

    def set_welcome(self, hint):
        self._src = None
        self._backdrop = None
        self.cover.set_pixmap(None, logo=True)
        self.kicker.setText("SEU REPRODUTOR, SUAS REGRAS")
        self.title.setText("ReproDoctor")
        self.sub.setText("Solte arquivos, pastas ou playlists aqui — ou Ctrl+O para abrir.")
        self.chapter.setText("")
        self.hint.setText(hint)
        self.hint.show()
        self.update()

    def set_media(self, title, sub, pix, kicker=""):
        self._src = pix if pix is not None and not pix.isNull() else None
        self._backdrop = None
        self.cover.set_pixmap(self._src)
        self.kicker.setText(kicker.upper())
        self.title.setText(title)
        self.sub.setText(sub)
        self.hint.hide()
        self.update()

    def resizeEvent(self, e):
        self._backdrop = None
        super().resizeEvent(e)

    def mouseDoubleClickEvent(self, e):
        self.doubleClicked.emit()

    def paintEvent(self, e):
        if not self.c:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        rect = QRectF(self.rect())
        path = QPainterPath()
        path.addRoundedRect(rect.adjusted(0.5, 0.5, -0.5, -0.5), self.radius, self.radius)
        p.setClipPath(path)
        p.fillRect(rect, self.c["surface"])
        src = None
        if self.mode == "cover":
            src = self._src
        elif self.mode == "image":
            src = self._wall
        if src is not None and not src.isNull():
            if self._backdrop is None or self._backdrop.size() != self.size():
                if self.blur > 0:
                    tiny_side = int(4 + (100 - self.blur) * 0.9)
                    tiny = src.scaled(tiny_side, tiny_side, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
                    mid = tiny.scaled(tiny.width() * 5, tiny.height() * 5, Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
                else:
                    mid = src
                big = mid.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
                self._backdrop = big.copy((big.width() - self.width()) // 2, (big.height() - self.height()) // 2,
                                          self.width(), self.height())
            p.setOpacity(self.opacity)
            p.drawPixmap(0, 0, self._backdrop)
            p.setOpacity(1.0)
            g = QLinearGradient(0, 0, 0, self.height())
            top = QColor(self.c["surface"])
            top.setAlpha(120)
            bottom = QColor(self.c["bg"])
            bottom.setAlpha(235)
            g.setColorAt(0, top)
            g.setColorAt(1, bottom)
            p.fillRect(rect, g)
        if self.mode != "none" and (src is None or self.mode == "gradient") and self.glow:
            g = QRadialGradient(QPointF(self.width() / 2, self.height() * 0.32), max(self.width(), self.height()) * 0.6)
            glow = QColor(self.c["accent"])
            glow.setAlpha(self.glow)
            g.setColorAt(0, glow)
            g.setColorAt(1, QColor(0, 0, 0, 0))
            p.fillRect(rect, g)
        p.setClipping(False)
        p.setPen(self.c["border"])
        p.setBrush(Qt.NoBrush)
        p.drawPath(path)
        p.end()


# ---------------------------------------------------------------------------
class Toast(QWidget):
    """Mensagem flutuante (OSD) que aparece sobre tudo, inclusive vídeo."""

    def __init__(self, host):
        super().__init__(None, Qt.ToolTip | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.host = host
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(16, 11, 20, 11)
        lay.setSpacing(10)
        self.icon = QLabel()
        self.text = QLabel()
        f = self.text.font()
        f.setPointSizeF(f.pointSizeF() * 1.12)
        f.setWeight(60)
        self.text.setFont(f)
        lay.addWidget(self.icon)
        lay.addWidget(self.text)
        self.c = {"bg": QColor(30, 30, 30, 235), "border": QColor(60, 60, 60), "text": QColor("white")}
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self._fade_out)
        self.anim = QPropertyAnimation(self, b"windowOpacity", self)
        self.anim.setEasingCurve(QEasingCurve.OutCubic)

    def set_colors(self, t):
        bg = QColor(t["elevated"])
        bg.setAlpha(242)
        self.c = {"bg": bg, "border": QColor(t["border"]), "text": QColor(t["text"])}
        self.text.setStyleSheet(f"color:{t['text']}; background: transparent;")

    def show_message(self, text, icon_name="info", ms=1300):
        self.icon.setPixmap(icons.pixmap(icon_name, 18, "accent"))
        self.text.setText(text)
        self.adjustSize()
        h = self.host
        anchor = h.mapToGlobal(QPoint(h.width() // 2 - self.width() // 2, 26))
        self.move(anchor)
        if not self.isVisible():
            self.setWindowOpacity(0.0)
            self.show()
        self.anim.stop()
        self.anim.setDuration(140)
        self.anim.setStartValue(self.windowOpacity())
        self.anim.setEndValue(1.0)
        try:
            self.anim.finished.disconnect()
        except TypeError:
            pass
        self.anim.start()
        self.timer.start(ms)

    def _fade_out(self):
        self.anim.stop()
        self.anim.setDuration(380)
        self.anim.setStartValue(self.windowOpacity())
        self.anim.setEndValue(0.0)
        try:
            self.anim.finished.disconnect()
        except TypeError:
            pass
        self.anim.finished.connect(self.hide)
        self.anim.start()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(self.c["border"])
        p.setBrush(self.c["bg"])
        p.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5), 14, 14)
        p.end()


# ---------------------------------------------------------------------------
def chip_grid(items, columns, on_click, current=None):
    """items: [(rotulo, valor)] -> QWidget com botões em cápsula."""
    w = QWidget()
    g = QGridLayout(w)
    g.setContentsMargins(0, 0, 0, 0)
    g.setSpacing(6)
    for i, (label, value) in enumerate(items):
        b = QPushButton(label)
        b.setObjectName("Chip")
        b.setCheckable(True)
        b.setFocusPolicy(Qt.NoFocus)
        b.setCursor(Qt.PointingHandCursor)
        if current is not None and value == current:
            b.setChecked(True)
        b.clicked.connect(lambda _=False, v=value: on_click(v))
        g.addWidget(b, i // columns, i % columns)
    return w


def section_label(text):
    lab = QLabel(text.upper())
    lab.setObjectName("Muted")
    f = lab.font()
    f.setPointSizeF(f.pointSizeF() * 0.82)
    f.setLetterSpacing(f.AbsoluteSpacing, 1.2)
    f.setBold(True)
    lab.setFont(f)
    return lab
