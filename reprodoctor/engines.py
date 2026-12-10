"""Motores de reprodução.

* VlcEngine  -> libVLC (suporta praticamente todos os formatos: MKV, AVI, FLAC,
  OGG, OPUS, APE, WMA, M4B, MP3, MP4, streams...). Usado se o VLC (64 bits)
  estiver instalado ou se houver uma pasta 'vlc' portátil ao lado do programa.
* QtEngine   -> Qt Multimedia + Windows Media Foundation (embutido no Windows):
  MP3, MP4, M4A, M4B, AAC, WAV, WMA, WMV, FLAC, MOV, 3GP...
"""

import os
import sys

from PyQt5.QtCore import QObject, QTimer, QUrl, pyqtSignal
from PyQt5.QtGui import QColor, QPalette
from PyQt5.QtWidgets import QFrame


def app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class BaseEngine(QObject):
    positionChanged = pyqtSignal(int)
    durationChanged = pyqtSignal(int)
    stateChanged = pyqtSignal(str)          # 'playing' | 'paused' | 'stopped'
    endReached = pyqtSignal()
    errorOccurred = pyqtSignal(str)
    videoAvailableChanged = pyqtSignal(bool)
    tracksChanged = pyqtSignal()

    name = "?"
    max_volume = 100
    supports_tracks = False
    supports_equalizer = False
    supports_subtitle_file = False
    supports_snapshot = False

    def __init__(self, parent=None):
        super().__init__(parent)
        self.widget = None
        self._rate = 1.0

    # Interface comum ------------------------------------------------------
    def attach(self):
        pass

    def load(self, path, start_ms=0):
        raise NotImplementedError

    def play(self):
        raise NotImplementedError

    def pause(self):
        raise NotImplementedError

    def stop(self):
        raise NotImplementedError

    def set_position(self, ms):
        raise NotImplementedError

    def position(self):
        return 0

    def duration(self):
        return 0

    def set_rate(self, rate):
        raise NotImplementedError

    def set_volume(self, vol):
        raise NotImplementedError

    def set_muted(self, muted):
        raise NotImplementedError

    def chapters(self):
        return []

    def audio_tracks(self):
        return []

    def current_audio_track(self):
        return None

    def set_audio_track(self, tid):
        pass

    def subtitle_tracks(self):
        return []

    def current_subtitle(self):
        return None

    def set_subtitle(self, tid):
        pass

    def add_subtitle_file(self, path):
        pass

    def equalizer_presets(self):
        return []

    def set_equalizer_preset(self, idx):
        pass

    def snapshot(self, path):
        return False

    def adjust_subtitle_delay(self, ms):
        return None

    def adjust_audio_delay(self, ms):
        return None

    def set_aspect(self, ratio):
        return False

    def release(self):
        pass


# --------------------------------------------------------------------------
# libVLC
# --------------------------------------------------------------------------

def _find_vlc_dir():
    if sys.platform != "win32":
        return None
    cands = [os.path.join(app_dir(), "vlc")]
    for env in ("PROGRAMFILES", "PROGRAMW6432", "PROGRAMFILES(X86)"):
        p = os.environ.get(env)
        if p:
            cands.append(os.path.join(p, "VideoLAN", "VLC"))
    try:
        import winreg
        for view in (winreg.KEY_WOW64_64KEY, winreg.KEY_WOW64_32KEY):
            try:
                k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\VideoLAN\VLC", 0, winreg.KEY_READ | view)
                cands.append(winreg.QueryValueEx(k, "InstallDir")[0])
            except OSError:
                pass
    except ImportError:
        pass
    for d in cands:
        if d and os.path.isfile(os.path.join(d, "libvlc.dll")):
            return d
    return None


def load_vlc():
    """Tenta carregar o python-vlc + libVLC. Retorna (módulo, instância) ou (None, None)."""
    if sys.platform == "win32":
        d = _find_vlc_dir()
        if not d:
            return None, None
        os.environ["PYTHON_VLC_LIB_PATH"] = os.path.join(d, "libvlc.dll")
        os.environ["PYTHON_VLC_MODULE_PATH"] = os.path.join(d, "plugins")
        try:
            os.add_dll_directory(d)
        except (AttributeError, OSError):
            pass
    try:
        import vlc  # noqa
        inst = vlc.Instance(["--no-video-title-show", "--quiet", "--no-xlib"])
        if inst is None:
            return None, None
        return vlc, inst
    except Exception:
        return None, None


def _dec(x):
    if isinstance(x, bytes):
        return x.decode("utf-8", "replace")
    return str(x) if x is not None else ""


class VlcEngine(BaseEngine):
    name = "VLC (libVLC)"
    max_volume = 200
    supports_tracks = True
    supports_equalizer = True
    supports_subtitle_file = True
    supports_snapshot = True

    def __init__(self, vlc_mod, instance, parent=None):
        super().__init__(parent)
        self.vlc = vlc_mod
        self.instance = instance
        self.player = instance.media_player_new()
        self.player.video_set_mouse_input(False)
        self.player.video_set_key_input(False)
        self.widget = QFrame()
        pal = self.widget.palette()
        pal.setColor(QPalette.Window, QColor(0, 0, 0))
        self.widget.setPalette(pal)
        self.widget.setAutoFillBackground(True)
        self._attached = False
        self._pending_seek = None
        self._duration = -1
        self._state = "stopped"
        self._ended = False
        self._errored = False
        self._has_video = False
        self._tracks_emitted = False
        self._eq = None
        self.timer = QTimer(self)
        self.timer.setInterval(200)
        self.timer.timeout.connect(self._poll)
        self.timer.start()

    def attach(self):
        if self._attached:
            return
        wid = int(self.widget.winId())
        if sys.platform == "win32":
            self.player.set_hwnd(wid)
        elif sys.platform == "darwin":
            self.player.set_nsobject(wid)
        else:
            self.player.set_xwindow(wid)
        self._attached = True

    def load(self, path, start_ms=0):
        self.attach()
        media = self.instance.media_new(path)
        self.player.set_media(media)
        self._pending_seek = start_ms if start_ms and start_ms > 0 else None
        self._duration = -1
        self._ended = False
        self._errored = False
        self._tracks_emitted = False
        self.player.play()

    def play(self):
        st = self.player.get_state()
        S = self.vlc.State
        if st in (S.Ended, S.Stopped, S.Error, S.NothingSpecial):
            self.player.stop()
            self._ended = False
            self.player.play()
        else:
            self.player.set_pause(0)

    def pause(self):
        self.player.set_pause(1)

    def stop(self):
        self.player.stop()

    def set_position(self, ms):
        ms = max(0, int(ms))
        if self.player.is_seekable():
            if self._ended:
                self.play()
            self.player.set_time(ms)
            self.positionChanged.emit(ms)
        else:
            self._pending_seek = ms

    def position(self):
        return max(0, self.player.get_time())

    def duration(self):
        return max(0, self._duration)

    def set_rate(self, rate):
        self._rate = rate
        self.player.set_rate(rate)

    def set_volume(self, vol):
        self.player.audio_set_volume(int(vol))

    def set_muted(self, muted):
        self.player.audio_set_mute(bool(muted))

    def _poll(self):
        S = self.vlc.State
        st = self.player.get_state()
        if st == S.Playing:
            new = "playing"
            if abs(self.player.get_rate() - self._rate) > 0.001:
                self.player.set_rate(self._rate)
            if self._pending_seek is not None and self.player.is_seekable():
                self.player.set_time(int(self._pending_seek))
                self._pending_seek = None
            if not self._tracks_emitted:
                self._tracks_emitted = True
                self.tracksChanged.emit()
        elif st == S.Paused:
            new = "paused"
        elif st in (S.Opening, S.Buffering):
            new = self._state
        else:
            new = "stopped"
        if new != self._state:
            self._state = new
            self.stateChanged.emit(new)
        length = self.player.get_length()
        if length > 0 and length != self._duration:
            self._duration = length
            self.durationChanged.emit(length)
        if st in (S.Playing, S.Paused):
            t = self.player.get_time()
            if t >= 0:
                self.positionChanged.emit(t)
        hv = self.player.has_vout() > 0
        if hv != self._has_video:
            self._has_video = hv
            self.videoAvailableChanged.emit(hv)
        if st == S.Ended and not self._ended:
            self._ended = True
            self.endReached.emit()
        if st == S.Error and not self._errored:
            self._errored = True
            self.errorOccurred.emit("O VLC não conseguiu abrir/reproduzir esta mídia.")

    def chapters(self):
        try:
            descs = self.player.get_full_chapter_descriptions(-1) or []
            return [(int(c.time_offset), _dec(c.name) or f"Capítulo {i + 1}") for i, c in enumerate(descs)]
        except Exception:
            return []

    def audio_tracks(self):
        try:
            return [(tid, _dec(n)) for tid, n in (self.player.audio_get_track_description() or [])]
        except Exception:
            return []

    def current_audio_track(self):
        return self.player.audio_get_track()

    def set_audio_track(self, tid):
        self.player.audio_set_track(tid)

    def subtitle_tracks(self):
        try:
            return [(tid, _dec(n)) for tid, n in (self.player.video_get_spu_description() or [])]
        except Exception:
            return []

    def current_subtitle(self):
        return self.player.video_get_spu()

    def set_subtitle(self, tid):
        self.player.video_set_spu(tid)

    def add_subtitle_file(self, path):
        uri = QUrl.fromLocalFile(path).toString()
        try:
            self.player.add_slave(self.vlc.MediaSlaveType.subtitle, uri, True)
        except Exception:
            self.player.video_set_subtitle_file(path)

    def equalizer_presets(self):
        try:
            n = self.vlc.libvlc_audio_equalizer_get_preset_count()
            return [_dec(self.vlc.libvlc_audio_equalizer_get_preset_name(i)) for i in range(n)]
        except Exception:
            return []

    def set_equalizer_preset(self, idx):
        try:
            if idx is None or idx < 0:
                self.player.set_equalizer(None)
                self._eq = None
            else:
                self._eq = self.vlc.libvlc_audio_equalizer_new_from_preset(idx)
                self.player.set_equalizer(self._eq)
        except Exception:
            pass

    def snapshot(self, path):
        try:
            return self.player.video_take_snapshot(0, path, 0, 0) == 0
        except Exception:
            return False

    def adjust_subtitle_delay(self, ms):
        v = self.player.video_get_spu_delay() + int(ms) * 1000
        self.player.video_set_spu_delay(v)
        return v // 1000

    def adjust_audio_delay(self, ms):
        v = self.player.audio_get_delay() + int(ms) * 1000
        self.player.audio_set_delay(v)
        return v // 1000

    def set_aspect(self, ratio):
        self.player.video_set_aspect_ratio(ratio or None)
        return True

    def release(self):
        self.timer.stop()
        try:
            self.player.stop()
            self.player.release()
        except Exception:
            pass


# --------------------------------------------------------------------------
# Qt Multimedia (Windows Media Foundation)
# --------------------------------------------------------------------------

class QtEngine(BaseEngine):
    name = "Windows Media Foundation (Qt)"
    supports_snapshot = True

    def __init__(self, parent=None):
        super().__init__(parent)
        from PyQt5.QtMultimedia import QMediaPlayer
        from PyQt5.QtMultimediaWidgets import QVideoWidget
        self.QMP = QMediaPlayer
        self.player = QMediaPlayer(self)
        self.widget = QVideoWidget()
        self.player.setVideoOutput(self.widget)
        self._pending_seek = None
        self.player.positionChanged.connect(lambda ms: self.positionChanged.emit(int(ms)))
        self.player.durationChanged.connect(self._on_duration)
        self.player.stateChanged.connect(self._on_state)
        self.player.mediaStatusChanged.connect(self._on_status)
        self.player.seekableChanged.connect(self._apply_pending)
        self.player.videoAvailableChanged.connect(lambda v: self.videoAvailableChanged.emit(bool(v)))
        self.player.error.connect(self._on_error)

    def load(self, path, start_ms=0):
        from PyQt5.QtMultimedia import QMediaContent
        url = QUrl(path) if "://" in path else QUrl.fromLocalFile(path)
        self._pending_seek = start_ms if start_ms and start_ms > 0 else None
        self.player.setMedia(QMediaContent(url))
        self.player.setPlaybackRate(self._rate)
        self.player.play()

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def set_position(self, ms):
        if self.player.isSeekable():
            self.player.setPosition(max(0, int(ms)))
        else:
            self._pending_seek = ms

    def position(self):
        return self.player.position()

    def duration(self):
        return self.player.duration()

    def set_rate(self, rate):
        self._rate = rate
        self.player.setPlaybackRate(rate)

    def set_volume(self, vol):
        self.player.setVolume(int(min(100, vol)))

    def set_muted(self, muted):
        self.player.setMuted(bool(muted))

    def _apply_pending(self, *_):
        if self._pending_seek is not None and self.player.isSeekable():
            self.player.setPosition(int(self._pending_seek))
            self._pending_seek = None

    def _on_duration(self, d):
        self.durationChanged.emit(int(d))
        self._apply_pending()

    def _on_state(self, st):
        m = {self.QMP.PlayingState: "playing", self.QMP.PausedState: "paused"}.get(st, "stopped")
        if m == "playing" and abs(self.player.playbackRate() - self._rate) > 0.001:
            self.player.setPlaybackRate(self._rate)
        self.stateChanged.emit(m)

    def _on_status(self, status):
        if status in (self.QMP.LoadedMedia, self.QMP.BufferedMedia):
            self._apply_pending()
            if abs(self.player.playbackRate() - self._rate) > 0.001:
                self.player.setPlaybackRate(self._rate)
        elif status == self.QMP.EndOfMedia:
            self.endReached.emit()
        elif status == self.QMP.InvalidMedia:
            self.errorOccurred.emit(
                "Formato não suportado pelo Windows Media Foundation. "
                "Instale o VLC (64 bits) para suportar todos os formatos.")

    def _on_error(self, err):
        if err != self.QMP.NoError and self.player.mediaStatus() != self.QMP.InvalidMedia:
            self.errorOccurred.emit(self.player.errorString() or "Erro de reprodução.")

    def snapshot(self, path):
        return self.widget.grab().save(path)

    def release(self):
        self.player.stop()


def create_engine(preference="auto", parent=None):
    """preference: 'auto' | 'vlc' | 'qt'."""
    if preference in ("auto", "vlc"):
        mod, inst = load_vlc()
        if mod:
            return VlcEngine(mod, inst, parent)
    return QtEngine(parent)
