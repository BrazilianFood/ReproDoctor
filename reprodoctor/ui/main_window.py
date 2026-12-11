"""Janela principal.

Regra de ouro deste arquivo: a interface nunca faz nada sozinha. Cada botão,
menu e tecla executa um *comando* registrado em ``_register_commands`` — o
mesmo que você pode chamar pela paleta (Ctrl+K), pelo keymap.conf ou por um
plugin. Se existe um botão, existe um comando; se existe um comando, você
pode colocá-lo em qualquer tecla.
"""

import json
import os
import random
import re
import time

from PyQt5.QtCore import QEvent, QSize, Qt, QTimer, QUrl
from PyQt5.QtGui import QDesktopServices, QKeySequence, QPixmap
from PyQt5.QtWidgets import (QAction, QActionGroup, QApplication, QFileDialog, QFrame, QGridLayout,
                             QHBoxLayout, QInputDialog, QLabel, QLineEdit, QListWidget, QListWidgetItem,
                             QMainWindow, QMenu, QMessageBox, QShortcut, QSlider, QSplitter,
                             QStackedWidget, QSystemTrayIcon, QToolButton, QVBoxLayout, QWidget,
                             QWidgetAction)

from .. import __author__, __version__, icons, keymap, plugins, theme
from ..commands import CommandError, CommandRegistry, arg, parse_time
from ..engines import QtEngine, create_engine
from ..mp4meta import read_mp4_info
from ..paths import app_dir, edit_text_file, open_in_explorer, user_dir, user_path
from ..settings import Settings
from .widgets import (IconButton, Pill, PlayButton, SeekBar, Stage, Toast, chip_grid, fmt_speed,
                      fmt_time, section_label)

APP_NAME = "ReproDoctor"

AUDIO_EXT = (
    ".mp3", ".m4a", ".m4b", ".aac", ".flac", ".wav", ".ogg", ".oga", ".opus", ".wma", ".ape",
    ".alac", ".aiff", ".aif", ".aifc", ".mka", ".ac3", ".eac3", ".dts", ".amr", ".mid", ".midi",
    ".wv", ".mpc", ".tta", ".caf", ".au", ".snd", ".mp2", ".mpa", ".m4r", ".spx", ".dsf", ".dff",
    ".mod", ".xm", ".it", ".s3m", ".ra",
)
VIDEO_EXT = (
    ".mp4", ".m4v", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".f4v", ".webm", ".mpg", ".mpeg",
    ".mpe", ".m1v", ".m2v", ".ts", ".m2ts", ".mts", ".3gp", ".3g2", ".ogv", ".vob", ".divx",
    ".xvid", ".rm", ".rmvb", ".asf", ".dv", ".mxf", ".hevc", ".h264", ".y4m",
)
PLAYLIST_EXT = (".m3u", ".m3u8", ".pls")
SUB_EXT = (".srt", ".ass", ".ssa", ".sub", ".vtt", ".idx", ".smi")
MEDIA_EXT = set(AUDIO_EXT + VIDEO_EXT)
MP4_FAMILY = {".mp4", ".m4a", ".m4b", ".m4v", ".mov", ".3gp", ".3g2", ".m4r", ".f4v"}
SPEED_MIN, SPEED_MAX = 0.25, 4.0
ASPECTS = ["", "16:9", "4:3", "21:9", "1:1", "16:10", "5:4", "2.35:1"]


def ext_of(path):
    return os.path.splitext(path.split("?")[0])[1].lower()


def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def is_url(p):
    return "://" in p and not p.lower().startswith("file://")


def parse_playlist(path):
    out = []
    base = os.path.dirname(path)
    try:
        with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
            lines = [ln.strip() for ln in f]
    except OSError:
        return out
    if ext_of(path) == ".pls":
        entries = [ln.split("=", 1)[1].strip() for ln in lines if re.match(r"(?i)^file\d+=", ln)]
    else:
        entries = [ln for ln in lines if ln and not ln.startswith("#")]
    for e in entries:
        if e.lower().startswith("file://"):
            out.append(QUrl(e).toLocalFile())
        elif is_url(e):
            out.append(e)
        else:
            out.append(os.path.normpath(e if os.path.isabs(e) else os.path.join(base, e)))
    return out


class MainWindow(QMainWindow):
    def __init__(self, files=None, settings=None, engine=None):
        super().__init__()
        self.settings = settings or Settings()
        self.commands = CommandRegistry()
        self.events = {}
        self.shortcuts = []
        self.bindings = []
        self.plugin_report = []
        self.tokens = theme.resolve(self.settings)
        self.engine = engine or create_engine(self.settings["engine"], self)
        self.engine.setParent(self)
        self.setWindowIcon(icons.app_icon())
        self.setWindowTitle(APP_NAME)
        self.setAcceptDrops(True)

        self.playlist = []
        self.current = -1
        self.current_path = None
        self.pos = 0
        self.duration = 0
        self.state = "stopped"
        self.chapters = []
        self.cur_chapter = -1
        self.ab = [None, None]
        self.speed = float(self.settings["default_speed"])
        self.volume = int(self.settings["volume"])
        self.muted = bool(self.settings["muted"])
        self.shuffle_history = []
        self.show_remaining = False
        self.eq_index = -1
        self.aspect_index = 0
        self._quitting = False
        self._mini_geo = None
        self._was_max = False

        self.sleep_mode = None        # None | 'time' | 'track' | 'chapter'
        self.sleep_remaining = 0
        self.sleep_wall = False
        self.sleep_base_volume = None

        self._register_commands()
        self._build_ui()
        self._connect_engine()
        self.toast = Toast(self)
        self.apply_theme()
        self.build_menus()
        self.reload_keymap()
        self._build_tray()

        self.engine.set_rate(self.speed)
        self.engine.set_volume(self.volume)
        self.engine.set_muted(self.muted)
        self._update_speed_ui()
        self._update_volume_ui()
        self._update_sleep_ui()
        self._update_mode_ui()

        self.tick = QTimer(self)
        self.tick.setInterval(1000)
        self.tick.timeout.connect(self._sleep_tick)
        self.tick.start()
        self.autosave = QTimer(self)
        self.autosave.setInterval(5000)
        self.autosave.timeout.connect(self._autosave)
        self.autosave.start()
        self.idle = QTimer(self)
        self.idle.setSingleShot(True)
        self.idle.setInterval(2600)
        self.idle.timeout.connect(self._hide_chrome_if_fullscreen)
        QApplication.instance().installEventFilter(self)

        geo = self.settings.get("geometry")
        if geo:
            try:
                self.restoreGeometry(bytes.fromhex(geo))
            except ValueError:
                pass
        else:
            self.resize(1180, 740)
        self.menuBar().setVisible(self.settings["show_menubar"])
        self.sidebar.setVisible(self.settings["sidebar_visible"])
        if self.settings["always_on_top"]:
            self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        saved = [p for p in self.settings["playlist"] if is_url(p) or os.path.exists(p)]
        if saved:
            self._add_to_playlist(saved)
            cur = self.settings.get("current", -1)
            if 0 <= cur < len(self.playlist):
                self._select_without_play(cur)
        if not self.current_path:
            self.stage.set_welcome(self._welcome_hint())
        if self.settings["plugins_enabled"]:
            self.plugin_report = plugins.load_all(self)
            if any(self.plugin_report):
                self.build_menus()
        if files:
            self.open_paths(files)
        self.statusBar().showMessage(self._engine_message(), 0)
        self.stage.setFocus()

    # ═════════════════════════════════════════════════════════════════
    #  Comandos
    # ═════════════════════════════════════════════════════════════════
    def _register_commands(self):
        R = self.commands.add
        s = self.settings
        f = float

        # Reprodução
        R("play-pause", "Reproduzir / pausar", "Reprodução", lambda a: self.toggle_play())
        R("play", "Reproduzir", "Reprodução", lambda a: self.engine.play() if self.state == "paused" else self.toggle_play())
        R("pause", "Pausar", "Reprodução", lambda a: self.engine.pause())
        R("stop", "Parar", "Reprodução", lambda a: self.stop())
        R("next", "Próxima faixa", "Reprodução", lambda a: self.next_track())
        R("prev", "Faixa anterior", "Reprodução", lambda a: self.prev_track())
        R("seek", "Saltar (relativo)", "Reprodução", lambda a: self.skip(f(arg(a, 0))), "<±segundos>",
          "Salta N segundos para frente (+) ou para trás (-). Aceita mm:ss.")
        R("seek-to", "Ir para posição", "Reprodução", lambda a: self.cmd_seek_to(arg(a, 0)), "<tempo|%>",
          "Posição absoluta: 90, 1:30, 1:02:03 ou 50%.")
        R("skip-back", "Voltar (preferência)", "Reprodução", lambda a: self.skip(-s["skip_back"]))
        R("skip-forward", "Avançar (preferência)", "Reprodução", lambda a: self.skip(s["skip_forward"]))
        R("goto-time", "Ir para o tempo…", "Reprodução", lambda a: self.goto_time())
        R("play-index", "Tocar item da fila", "Reprodução", lambda a: self.play_index(int(arg(a, 0)) - 1), "<n>")

        # Velocidade
        R("speed", "Definir velocidade", "Velocidade", lambda a: self.set_speed(f(arg(a, 0))), "<valor>",
          "De 0,25× a 4×. O padrão de fábrica é 1× (ajuste em default_speed).")
        R("speed-add", "Somar à velocidade", "Velocidade", lambda a: self.set_speed(self.speed + f(arg(a, 0))), "<±delta>")
        R("speed-step", "Passo de velocidade", "Velocidade",
          lambda a: self.set_speed(self.speed + f(arg(a, 0, "1")) * s["speed_step"]), "[±n]")
        R("speed-mul", "Multiplicar velocidade", "Velocidade", lambda a: self.set_speed(self.speed * f(arg(a, 0))), "<fator>")
        R("speed-reset", "Velocidade padrão", "Velocidade", lambda a: self.set_speed(s["default_speed"]))
        R("speed-cycle", "Alternar entre velocidades", "Velocidade", self.cmd_speed_cycle, "<v1> <v2> [...]")
        R("speed-dialog", "Velocidade personalizada…", "Velocidade", lambda a: self.custom_speed())

        # Volume
        R("volume", "Definir volume", "Volume", lambda a: self.set_volume(int(f(arg(a, 0))), osd=True), "<0-200>")
        R("volume-add", "Somar ao volume", "Volume", lambda a: self.set_volume(self.volume + int(f(arg(a, 0))), osd=True), "<±n>")
        R("volume-step", "Passo de volume", "Volume",
          lambda a: self.set_volume(self.volume + int(f(arg(a, 0, "1")) * s["volume_step"]), osd=True), "[±n]")
        R("mute", "Mudo", "Volume", lambda a: self.toggle_mute())

        # Capítulos
        R("chapter-next", "Próximo capítulo", "Capítulos", lambda a: self.next_chapter())
        R("chapter-prev", "Capítulo anterior", "Capítulos", lambda a: self.prev_chapter())
        R("chapter", "Ir para capítulo", "Capítulos", lambda a: self.goto_chapter(int(arg(a, 0)) - 1), "<n>")

        # Timer
        R("sleep", "Timer: minutos", "Timer", lambda a: self.sleep_start_minutes(f(arg(a, 0))), "<minutos>")
        R("sleep-at", "Timer: às hh:mm", "Timer", lambda a: self.sleep_at(arg(a, 0)), "<hh:mm>",
          "Pausa num horário do relógio (conta mesmo pausado).")
        R("sleep-end-track", "Timer: fim da faixa", "Timer", lambda a: self._sleep_start_mode("track"))
        R("sleep-end-chapter", "Timer: fim do capítulo", "Timer", lambda a: self._sleep_start_mode("chapter"))
        R("sleep-off", "Timer: desligar", "Timer", lambda a: self.sleep_cancel())
        R("sleep-toggle", "Timer: ligar/desligar", "Timer", lambda a: self.toggle_sleep(),
          doc="Liga com a última duração usada, ou desliga.")
        R("sleep-extend", "Timer: estender", "Timer", lambda a: self.sleep_extend(f(arg(a, 0, "5"))), "[minutos]")
        R("sleep-dialog", "Timer: personalizado…", "Timer", lambda a: self.sleep_custom())

        # Marcadores e laços
        R("bookmark-add", "Adicionar marcador", "Marcadores", lambda a: self.add_bookmark(" ".join(a) or None), "[rótulo]")
        R("bookmark-next", "Próximo marcador", "Marcadores", lambda a: self.jump_bookmark(1))
        R("bookmark-prev", "Marcador anterior", "Marcadores", lambda a: self.jump_bookmark(-1))
        R("ab-loop", "Repetição A-B", "Marcadores", lambda a: self.cycle_ab(),
          doc="1º uso marca A, 2º marca B, 3º desliga.")
        R("repeat", "Repetir", "Fila", lambda a: self.set_repeat(arg(a, 0, "cycle")), "[off|all|one|cycle]")
        R("shuffle", "Aleatório", "Fila", lambda a: self.set_shuffle(None if not a else a[0] in ("on", "1", "true")), "[on|off]")

        # Arquivos e fila
        R("open-files", "Abrir arquivos…", "Arquivos", lambda a: self.open_files())
        R("open-folder", "Abrir pasta…", "Arquivos", lambda a: self.open_folder())
        R("open-url", "Abrir URL…", "Arquivos", lambda a: self.open_url(" ".join(a) or None), "[url]")
        R("open", "Abrir caminhos", "Arquivos", lambda a: self.open_paths(a), "<caminho> [...]")
        R("enqueue", "Adicionar à fila", "Arquivos", lambda a: self.add_paths(a), "<caminho> [...]")
        R("playlist-save", "Salvar playlist…", "Fila", lambda a: self.save_playlist(" ".join(a) or None), "[arquivo]")
        R("playlist-load", "Carregar playlist…", "Fila", lambda a: self.load_playlist(" ".join(a) or None), "[arquivo]")
        R("playlist-clear", "Limpar fila", "Fila", lambda a: self.clear_playlist())
        R("playlist-remove", "Remover selecionados", "Fila", lambda a: self.remove_selected())
        R("playlist-sort", "Ordenar fila", "Fila", lambda a: self.sort_playlist(arg(a, 0, "natural")),
          "[natural|name|path|reverse|random]")
        R("reveal-in-folder", "Mostrar na pasta", "Arquivos", lambda a: self.current_path and not is_url(self.current_path)
          and open_in_explorer(self.current_path))
        R("copy-path", "Copiar caminho", "Arquivos", lambda a: self._copy(self.current_path or "", "Caminho copiado"))
        R("copy-timestamp", "Copiar tempo atual", "Arquivos", lambda a: self._copy(fmt_time(self.pos), f"{fmt_time(self.pos)} copiado"))

        # Interface
        R("palette", "Paleta de comandos", "Interface", lambda a: self.open_palette())
        R("fullscreen", "Tela cheia", "Interface", lambda a: self.toggle_fullscreen())
        R("fullscreen-exit", "Sair da tela cheia / mini", "Interface", lambda a: self.exit_fullscreen())
        R("sidebar-toggle", "Barra lateral", "Interface", lambda a: self.toggle_sidebar())
        R("menubar-toggle", "Barra de menus", "Interface", lambda a: self.toggle_menubar())
        R("mini-toggle", "Modo mini", "Interface", lambda a: self.toggle_mini())
        R("on-top-toggle", "Sempre no topo", "Interface", lambda a: self.toggle_on_top())
        R("theme", "Tema", "Interface", lambda a: self.set_theme(" ".join(a)), "<nome>")
        R("theme-cycle", "Próximo tema", "Interface", lambda a: self.cycle_theme())
        R("accent", "Cor de destaque", "Interface", lambda a: self.set_accent(arg(a, 0, "reset")), "<#rrggbb|reset>")
        R("ui-zoom", "Escala da interface", "Interface", lambda a: self.ui_zoom(arg(a, 0)), "<±delta|valor>")
        R("osd", "Mostrar mensagem", "Interface", lambda a: self.osd(" ".join(a), "info"), "<texto>")
        R("info", "Informações da mídia", "Interface", lambda a: self.show_info())
        R("help-keys", "Atalhos de teclado", "Interface", lambda a: self.show_shortcuts())
        R("preferences", "Preferências…", "Interface", lambda a: self.preferences())
        R("keymap-editor", "Editor de atalhos…", "Interface", lambda a: self.keymap_editor())
        R("about", "Sobre", "Interface", lambda a: self.about())

        # Vídeo e faixas
        R("snapshot", "Capturar imagem", "Vídeo", lambda a: self.snapshot())
        R("sub-cycle", "Próxima legenda", "Vídeo", lambda a: self._cycle_track("sub"))
        R("sub-load", "Carregar legenda…", "Vídeo", lambda a: self.load_subtitle(" ".join(a) or None), "[arquivo]")
        R("sub-delay", "Atraso da legenda", "Vídeo", lambda a: self._delay("sub", int(f(arg(a, 0)))), "<±ms>")
        R("audio-cycle", "Próxima faixa de áudio", "Vídeo", lambda a: self._cycle_track("audio"))
        R("audio-delay", "Atraso do áudio", "Vídeo", lambda a: self._delay("audio", int(f(arg(a, 0)))), "<±ms>")
        R("aspect", "Proporção da imagem", "Vídeo", lambda a: self.set_aspect(arg(a, 0, "reset")), "<16:9|4:3|...|reset>")
        R("aspect-cycle", "Alternar proporção", "Vídeo", lambda a: self.set_aspect(None))
        R("equalizer", "Equalizador", "Vídeo", lambda a: self._set_eq(-1 if arg(a, 0, "off") == "off" else int(a[0])), "<n|off>")

        # Sistema: poder total
        R("bind", "Criar atalho", "Sistema", self.cmd_bind, "<tecla> <comando...>",
          'Ex.: bind F12 "speed 1; osd Normal". Grava no keymap.conf.')
        R("unbind", "Remover atalho", "Sistema", lambda a: self.cmd_unbind(arg(a, 0)), "<tecla>")
        R("set", "Alterar preferência", "Sistema", self.cmd_set, "<chave> <valor-json>",
          "Edita qualquer chave do settings.json. Ex.: set skip_back 15")
        R("toggle", "Alternar preferência", "Sistema", lambda a: self.cmd_set([arg(a, 0), json.dumps(not self.settings.get(a[0]))]), "<chave>")
        R("config-open", "Abrir configuração", "Sistema", lambda a: self.config_open(arg(a, 0, "folder")),
          "[folder|keymap|qss|settings|themes|plugins]")
        R("config-reload", "Recarregar configuração", "Sistema", lambda a: self.config_reload(),
          doc="Relê keymap.conf, temas, user.qss e plugins.")
        # Aparência avançada
        R("theme-import", "Importar tema público", "Aparência", lambda a: self.import_theme(" ".join(a) or None), "[arquivo]",
          "Converte temas do VS Code (.json), base16/base24 (.yaml) e Windows Terminal (.json) em temas ReproDoctor.")
        R("backdrop", "Fundo do palco", "Aparência", lambda a: self._appearance("backdrop", arg(a, 0), ("cover", "gradient", "image", "none")),
          "<cover|gradient|image|none>", "cover = capa desfocada; gradient = brilho da cor; image = papel de parede; none = liso.")
        R("wallpaper", "Papel de parede", "Aparência", lambda a: self.set_wallpaper(" ".join(a) or None), "[imagem|none]",
          "Define a imagem de fundo do palco e liga o modo image.")
        R("backdrop-blur", "Desfoque do fundo", "Aparência", lambda a: self._appearance("backdrop_blur", int(f(arg(a, 0))), range(0, 101)), "<0-100>")
        R("backdrop-opacity", "Opacidade do fundo", "Aparência", lambda a: self._appearance("backdrop_opacity", round(f(arg(a, 0)), 2)), "<0-1>")
        R("glow", "Brilho da cor no palco", "Aparência", lambda a: self._appearance("glow", int(f(arg(a, 0))), range(0, 121)), "<0-120>")
        R("density", "Densidade", "Aparência", lambda a: self._appearance("density", arg(a, 0), ("compact", "normal", "comfortable")),
          "<compact|normal|comfortable>")
        R("radius", "Arredondamento", "Aparência", lambda a: self._appearance("radius", -1 if arg(a, 0) == "reset" else int(f(a[0])), range(-1, 29)),
          "<0-28|reset>")
        R("accent2", "Segunda cor (degradê)", "Aparência", lambda a: self.set_accent2(a[0] if a else None), "[#rrggbb|reset]",
          "Pinta o botão play e a barra de progresso com um degradê entre as duas cores.")
        R("icon-stroke", "Traço dos ícones", "Aparência", lambda a: self._appearance("icon_stroke", round(f(arg(a, 0)), 1)), "<1.0-3.0>")
        R("opacity", "Transparência da janela", "Aparência", lambda a: self._appearance("window_opacity", round(f(arg(a, 0)), 2)), "<0.3-1>")
        R("cover-size", "Tamanho máximo da capa", "Aparência", lambda a: self._appearance("cover_max", int(f(arg(a, 0)))), "<px>")
        R("title-scale", "Escala dos títulos", "Aparência", lambda a: self._appearance("title_scale", round(f(arg(a, 0)), 2)), "<0.6-2>")
        R("appearance-reset", "Restaurar aparência", "Aparência", lambda a: self.appearance_reset(),
          doc="Volta todas as chaves de aparência avançada ao padrão de fábrica (mantém o tema).")
        R("docs", "Abrir documentação", "Interface", lambda a: self.open_docs(arg(a, 0, "index")),
          "[index|manual|comandos|dicionario|protocolo|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]",
          "Documentar é viver: abre o guia pedido (local ou no GitHub).")
        R("dictionary", "Dicionário", "Interface", lambda a: self.dictionary(" ".join(a)),
          "[comando|chave|tema|nome]")
        R("theme-export", "Exportar tema", "Sistema", lambda a: open_in_explorer(theme.export(self.tokens, " ".join(a) or None)), "[nome]")
        R("quit", "Sair", "Sistema", lambda a: self.quit())

    def run_command(self, line):
        try:
            self.commands.run(line)
            self.emit("command", line)
        except CommandError as e:
            self.osd(str(e), "info")
        except Exception as e:  # nunca derrube o player por causa de um atalho
            self.osd(f"Erro em '{line}': {e}", "info")

    def emit(self, event, *args):
        for fn in list(self.events.get(event, [])):
            try:
                fn(*args)
            except Exception as e:
                self.statusBar().showMessage(f"Plugin falhou em {event}: {e}", 5000)

    # ═════════════════════════════════════════════════════════════════
    #  Atalhos
    # ═════════════════════════════════════════════════════════════════
    def reload_keymap(self):
        for sc in self.shortcuts:
            sc.setEnabled(False)
            sc.setParent(None)
            sc.deleteLater()
        self.shortcuts = []
        self.bindings = keymap.load()
        for key, line in self.bindings:
            seq = QKeySequence(key, QKeySequence.PortableText)
            if seq.isEmpty():
                continue
            sc = QShortcut(seq, self)
            sc.setContext(Qt.WindowShortcut)
            sc.setAutoRepeat(True)
            sc.activated.connect(lambda l=line: self.run_command(l))
            sc.activatedAmbiguously.connect(lambda k=key: self.osd(f"Atalho ambíguo: {k} (veja o editor de atalhos)"))
            self.shortcuts.append(sc)
        self.build_menus()

    def keys_for(self, command_line):
        """Teclas ligadas exatamente a esta linha (ou a este id sem argumentos)."""
        out = []
        for key, line in self.bindings:
            if line == command_line:
                out.append(keymap.display_key(key))
        return out

    def cmd_bind(self, a):
        if len(a) < 2:
            raise CommandError("uso: bind <tecla> <comando...>")
        key = keymap.normalize_key(a[0])
        line = " ".join(a[1:])
        entries = [(k, l) for k, l in keymap.load() if k != key] + [(key, line)]
        keymap.save(entries)
        self.reload_keymap()
        self.osd(f"{keymap.display_key(key)}  →  {line}", "keyboard")

    def cmd_unbind(self, key):
        key = keymap.normalize_key(key)
        entries = [(k, l) for k, l in keymap.load() if k != key]
        keymap.save(entries)
        self.reload_keymap()
        self.osd(f"{keymap.display_key(key)} liberada", "keyboard")

    def cmd_set(self, a):
        key = arg(a, 0)
        raw = " ".join(a[1:])
        try:
            value = json.loads(raw)
        except ValueError:
            value = raw
        self.settings[key] = value
        self.settings.save()
        self.apply_settings()
        self.osd(f"{key} = {json.dumps(value, ensure_ascii=False)}", "sliders")

    # ═════════════════════════════════════════════════════════════════
    #  Interface
    # ═════════════════════════════════════════════════════════════════
    def _engine_message(self):
        msg = f"Motor: {self.engine.name}"
        if isinstance(self.engine, QtEngine):
            msg += "  ·  instale o VLC (64 bits) para MKV, AVI, OGG, OPUS, APE e afins"
        return msg

    def _welcome_hint(self):
        k = self.keys_for("palette")
        h = self.keys_for("help-keys")
        return (f"{k[0] if k else 'Ctrl+K'}  abre a paleta de comandos     ·     "
                f"{h[0] if h else 'F1'}  mostra os atalhos")

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(12, 10, 12, 4)
        root.setSpacing(10)

        self.splitter = QSplitter(Qt.Horizontal)
        self.splitter.setHandleWidth(10)
        root.addWidget(self.splitter, 1)

        self.view = QStackedWidget()
        self.stage = Stage()
        self.stage.doubleClicked.connect(lambda: self.run_command("fullscreen"))
        self.stage.setFocusPolicy(Qt.StrongFocus)
        self.view.addWidget(self.stage)
        self.view.addWidget(self.engine.widget)
        self.engine.widget.installEventFilter(self)
        self.splitter.addWidget(self.view)

        # ── barra lateral ────────────────────────────────────────────
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        sv = QVBoxLayout(self.sidebar)
        sv.setContentsMargins(8, 10, 8, 8)
        sv.setSpacing(8)
        seg = QHBoxLayout()
        seg.setSpacing(4)
        self.seg_buttons = []
        for i, name in enumerate(("Fila", "Capítulos", "Marcadores")):
            b = QToolButton()
            b.setObjectName("Segment")
            b.setText(name)
            b.setCheckable(True)
            b.setAutoExclusive(True)
            b.setFocusPolicy(Qt.NoFocus)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, i=i: self.side_stack.setCurrentIndex(i))
            seg.addWidget(b)
            self.seg_buttons.append(b)
        seg.addStretch(1)
        sv.addLayout(seg)
        self.side_stack = QStackedWidget()
        self.side_stack.currentChanged.connect(lambda i: self.seg_buttons[i].setChecked(True))
        sv.addWidget(self.side_stack, 1)

        q = QWidget()
        qv = QVBoxLayout(q)
        qv.setContentsMargins(0, 0, 0, 0)
        qv.setSpacing(6)
        self.filter = QLineEdit()
        self.filter.setObjectName("Search")
        self.filter.setPlaceholderText("Filtrar fila…")
        self.filter.setClearButtonEnabled(True)
        self.filter.textChanged.connect(self._filter_queue)
        self.filter.setFocusPolicy(Qt.ClickFocus)
        self.filter.returnPressed.connect(lambda: self.stage.setFocus())
        qv.addWidget(self.filter)
        self.list = QListWidget()
        self.list.setDragDropMode(QListWidget.InternalMove)
        self.list.setSelectionMode(QListWidget.ExtendedSelection)
        self.list.itemDoubleClicked.connect(lambda it: self.play_index(self.list.row(it)))
        self.list.model().rowsMoved.connect(self._on_rows_moved)
        self.list.setContextMenuPolicy(Qt.CustomContextMenu)
        self.list.customContextMenuRequested.connect(self._queue_menu)
        qv.addWidget(self.list, 1)
        bar = QHBoxLayout()
        bar.setSpacing(2)
        for ic, tip, line in (("plus", "Adicionar arquivos", "open-files"), ("folder", "Adicionar pasta", "open-folder"),
                              ("link", "Abrir URL", "open-url"), ("trash", "Remover selecionados", "playlist-remove"),
                              ("up", "Subir", None), ("down", "Descer", None),
                              ("save", "Salvar playlist", "playlist-save")):
            b = IconButton(ic, tip, 17)
            if line:
                b.clicked.connect(lambda _=False, l=line: self.run_command(l))
            elif ic == "up":
                b.clicked.connect(lambda: self.move_selected(-1))
            else:
                b.clicked.connect(lambda: self.move_selected(1))
            bar.addWidget(b)
        bar.addStretch(1)
        self.sort_btn = IconButton("sliders", "Ordenar", 17)
        self.sort_btn.setPopupMode(QToolButton.InstantPopup)
        sm = QMenu(self.sort_btn)
        for label, how in (("Ordem natural", "natural"), ("Nome", "name"), ("Caminho", "path"),
                           ("Inverter", "reverse"), ("Embaralhar", "random")):
            sm.addAction(label, lambda h=how: self.run_command(f"playlist-sort {h}"))
        self.sort_btn.setMenu(sm)
        bar.addWidget(self.sort_btn)
        qv.addLayout(bar)
        self.side_stack.addWidget(q)

        self.chap_list = QListWidget()
        self.chap_list.itemDoubleClicked.connect(lambda it: self.goto_chapter(self.chap_list.row(it)))
        self.side_stack.addWidget(self.chap_list)

        bm = QWidget()
        bv = QVBoxLayout(bm)
        bv.setContentsMargins(0, 0, 0, 0)
        self.bm_list = QListWidget()
        self.bm_list.itemDoubleClicked.connect(lambda it: self.seek_to(it.data(Qt.UserRole)))
        bv.addWidget(self.bm_list, 1)
        bb = QHBoxLayout()
        b_add = IconButton("plus", "Adicionar marcador (B)", 17)
        b_add.clicked.connect(lambda: self.run_command("bookmark-add"))
        b_del = IconButton("trash", "Remover marcador", 17)
        b_del.clicked.connect(self.remove_bookmark)
        bb.addWidget(b_add)
        bb.addWidget(b_del)
        bb.addStretch(1)
        bv.addLayout(bb)
        self.side_stack.addWidget(bm)
        self.seg_buttons[0].setChecked(True)
        self.splitter.addWidget(self.sidebar)
        self.splitter.setStretchFactor(0, 3)
        self.splitter.setStretchFactor(1, 1)
        if self.settings.get("splitter"):
            try:
                self.splitter.restoreState(bytes.fromhex(self.settings["splitter"]))
            except ValueError:
                pass
        else:
            self.splitter.setSizes([820, 330])

        # ── transporte ──────────────────────────────────────────────
        self.transport = QWidget()
        self.transport.setObjectName("Transport")
        tv = QVBoxLayout(self.transport)
        tv.setContentsMargins(4, 0, 4, 0)
        tv.setSpacing(4)
        self.mini_title = QLabel("")
        self.mini_title.setObjectName("Muted")
        self.mini_title.hide()
        tv.addWidget(self.mini_title)
        srow = QHBoxLayout()
        self.lbl_pos = QLabel("00:00")
        self.lbl_pos.setObjectName("Mono")
        self.lbl_dur = QLabel("00:00")
        self.lbl_dur.setObjectName("Mono")
        self.lbl_dur.setCursor(Qt.PointingHandCursor)
        self.lbl_dur.setToolTip("Clique: duração total ⇄ tempo restante")
        self.lbl_dur.mousePressEvent = lambda e: self._toggle_remaining()
        self.seek = SeekBar()
        self.seek.seekRequested.connect(self.seek_to)
        srow.addWidget(self.lbl_pos)
        srow.addWidget(self.seek, 1)
        srow.addWidget(self.lbl_dur)
        tv.addLayout(srow)

        grid = QGridLayout()
        grid.setContentsMargins(0, 0, 0, 4)
        left = QHBoxLayout()
        left.setSpacing(8)
        self.p_speed = Pill("gauge", fmt_speed(self.speed), "Velocidade — clique para o painel")
        self.p_sleep = Pill("moon", "Timer", "Timer de suspensão")
        self.speed_menu = QMenu(self)
        self.speed_menu.aboutToShow.connect(self._fill_speed_menu)
        self.p_speed.setMenu(self.speed_menu)
        self.sleep_menu = QMenu(self)
        self.sleep_menu.aboutToShow.connect(self._fill_sleep_menu)
        self.p_sleep.setMenu(self.sleep_menu)
        left.addWidget(self.p_speed)
        left.addWidget(self.p_sleep)
        left.addStretch(1)

        center = QHBoxLayout()
        center.setSpacing(6)
        self.b_shuffle = IconButton("shuffle", "Aleatório", 18, checkable=True)
        self.b_shuffle.clicked.connect(lambda: self.run_command("shuffle"))
        self.b_prev = IconButton("prev", "Anterior", 20)
        self.b_prev.clicked.connect(lambda: self.run_command("prev"))
        self.b_back = IconButton(f"back:{self.settings['skip_back']}", "Voltar", 24)
        self.b_back.clicked.connect(lambda: self.run_command("skip-back"))
        self.b_play = PlayButton()
        self.b_play.clicked.connect(lambda: self.run_command("play-pause"))
        self.b_fwd = IconButton(f"fwd:{self.settings['skip_forward']}", "Avançar", 24)
        self.b_fwd.clicked.connect(lambda: self.run_command("skip-forward"))
        self.b_next = IconButton("next", "Próxima", 20)
        self.b_next.clicked.connect(lambda: self.run_command("next"))
        self.b_repeat = IconButton("repeat", "Repetir", 18)
        self.b_repeat.clicked.connect(lambda: self.run_command("repeat cycle"))
        for w in (self.b_shuffle, self.b_prev, self.b_back, self.b_play, self.b_fwd, self.b_next, self.b_repeat):
            center.addWidget(w)

        right = QHBoxLayout()
        right.setSpacing(4)
        right.addStretch(1)
        self.b_chap_prev = IconButton("chapters", "Próximo capítulo", 18)
        self.b_chap_prev.clicked.connect(lambda: self.run_command("chapter-next"))
        self.b_mute = IconButton("volume-2", "Mudo", 18)
        self.b_mute.clicked.connect(lambda: self.run_command("mute"))
        self.vol = QSlider(Qt.Horizontal)
        self.vol.setFocusPolicy(Qt.NoFocus)
        self.vol.setRange(0, self.engine.max_volume)
        self.vol.setFixedWidth(110)
        self.vol.valueChanged.connect(lambda v: self.set_volume(v))
        self.b_side = IconButton("sidebar", "Barra lateral", 18, checkable=True)
        self.b_side.clicked.connect(lambda: self.run_command("sidebar-toggle"))
        self.b_full = IconButton("expand", "Tela cheia", 18)
        self.b_full.clicked.connect(lambda: self.run_command("fullscreen"))
        self.b_cmd = IconButton("command", "Paleta de comandos (Ctrl+K)", 18)
        self.b_cmd.clicked.connect(lambda: self.run_command("palette"))
        for w in (self.b_chap_prev, self.b_mute, self.vol, self.b_side, self.b_full, self.b_cmd):
            right.addWidget(w)
        grid.addLayout(left, 0, 0)
        grid.addLayout(center, 0, 1)
        grid.addLayout(right, 0, 2)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(2, 1)
        tv.addLayout(grid)
        root.addWidget(self.transport)
        self.statusBar().setSizeGripEnabled(False)

    def _connect_engine(self):
        e = self.engine
        e.positionChanged.connect(self._on_position)
        e.durationChanged.connect(self._on_duration)
        e.stateChanged.connect(self._on_state)
        e.endReached.connect(self._on_end)
        e.errorOccurred.connect(self._on_error)
        e.videoAvailableChanged.connect(self._on_video)
        e.tracksChanged.connect(self._on_tracks)

    def apply_theme(self):
        self.tokens = theme.resolve(self.settings)
        theme.apply(QApplication.instance(), self.tokens)
        icons.set_colors(self.tokens)
        self.seek.set_colors(self.tokens)
        self.stage.set_colors(self.tokens)
        self.toast.set_colors(self.tokens)
        self.b_play.accent2 = self.tokens.get("accent2") or ""
        self.b_play.update()
        try:
            self.setWindowOpacity(min(1.0, max(0.3, float(self.tokens.get("window_opacity") or 1.0))))
        except (TypeError, ValueError):
            self.setWindowOpacity(1.0)
        self.setWindowIcon(icons.app_icon())
        if getattr(self, "tray", None):
            self.tray.setIcon(icons.app_icon())

    def apply_settings(self):
        self.apply_theme()
        self.menuBar().setVisible(self.settings["show_menubar"])
        self.sidebar.setVisible(self.settings["sidebar_visible"])
        self.b_back.set_icon_name(f"back:{self.settings['skip_back']}")
        self.b_fwd.set_icon_name(f"fwd:{self.settings['skip_forward']}")
        self._update_mode_ui()
        self._update_speed_ui()
        if getattr(self, "tray", None):
            self.tray.setVisible(self.settings["tray"])
        self.build_menus()

    def osd(self, text, icon="info"):
        self.statusBar().showMessage(text, 4000)
        if self.settings["osd"] and self.isVisible():
            self.toast.show_message(text, icon, int(self.settings["osd_ms"]))

    def showEvent(self, e):
        super().showEvent(e)
        self.engine.attach()

    # ── menus: espelho dos comandos ─────────────────────────────────
    def _mi(self, menu, text, line, checked=None, enabled=True):
        keys = self.keys_for(line)
        a = menu.addAction(text + (f"\t{keys[0]}" if keys else ""))
        a.triggered.connect(lambda _=False, l=line: self.run_command(l))
        if checked is not None:
            a.setCheckable(True)
            a.setChecked(bool(checked))
        a.setEnabled(enabled)
        return a

    def build_menus(self):
        mb = self.menuBar()
        mb.clear()
        M = self._mi
        m = mb.addMenu("&Arquivo")
        M(m, "Abrir arquivos…", "open-files")
        M(m, "Abrir pasta…", "open-folder")
        M(m, "Abrir URL…", "open-url")
        rec = m.addMenu("Recentes")
        rec.aboutToShow.connect(lambda r=rec: self._fill_recent(r))
        m.addSeparator()
        M(m, "Carregar playlist…", "playlist-load")
        M(m, "Salvar playlist…", "playlist-save")
        m.addSeparator()
        M(m, "Mostrar na pasta", "reveal-in-folder")
        M(m, "Copiar caminho", "copy-path")
        M(m, "Copiar tempo atual", "copy-timestamp")
        m.addSeparator()
        M(m, "Sair", "quit")

        m = mb.addMenu("&Reprodução")
        M(m, "Reproduzir / pausar", "play-pause")
        M(m, "Parar", "stop")
        M(m, "Faixa anterior", "prev")
        M(m, "Próxima faixa", "next")
        m.addSeparator()
        M(m, f"Voltar {self.settings['skip_back']} s", "skip-back")
        M(m, f"Avançar {self.settings['skip_forward']} s", "skip-forward")
        M(m, "Ir para o tempo…", "goto-time")
        M(m, "Reiniciar", "seek-to 0")
        m.addSeparator()
        M(m, "Capítulo anterior", "chapter-prev")
        M(m, "Próximo capítulo", "chapter-next")
        M(m, "Repetição A-B", "ab-loop")
        M(m, "Adicionar marcador", "bookmark-add")
        m.addSeparator()
        sp = m.addMenu("Velocidade")
        sp.aboutToShow.connect(lambda sp=sp: self._fill_speed_list(sp))
        sl = m.addMenu("Timer de suspensão")
        sl.aboutToShow.connect(lambda sl=sl: self._fill_sleep_list(sl))
        rp = m.addMenu("Repetir")
        for k, label in (("off", "Desligado"), ("all", "Toda a fila"), ("one", "Faixa atual")):
            M(rp, label, f"repeat {k}", checked=self.settings["repeat"] == k)
        M(m, "Aleatório", "shuffle", checked=self.settings["shuffle"])

        m = mb.addMenu("Á&udio")
        M(m, "Aumentar volume", "volume-step +1")
        M(m, "Diminuir volume", "volume-step -1")
        M(m, "Mudo", "mute", checked=self.muted)
        m.addSeparator()
        at = m.addMenu("Faixa de áudio")
        at.aboutToShow.connect(lambda at=at: self._fill_tracks(at, "audio"))
        M(m, "Atrasar áudio 50 ms", "audio-delay +50", enabled=self.engine.supports_tracks)
        M(m, "Adiantar áudio 50 ms", "audio-delay -50", enabled=self.engine.supports_tracks)
        eq = m.addMenu("Equalizador")
        eq.aboutToShow.connect(lambda eq=eq: self._fill_eq(eq))

        m = mb.addMenu("&Vídeo")
        M(m, "Tela cheia", "fullscreen")
        M(m, "Capturar imagem", "snapshot")
        asp = m.addMenu("Proporção")
        for r in ASPECTS:
            M(asp, r or "Automática", f"aspect {r or 'reset'}", enabled=self.engine.supports_tracks)
        st = m.addMenu("Legendas")
        st.aboutToShow.connect(lambda st=st: self._fill_tracks(st, "sub"))
        M(m, "Carregar legenda…", "sub-load", enabled=self.engine.supports_subtitle_file)
        M(m, "Atrasar legenda 100 ms", "sub-delay +100", enabled=self.engine.supports_tracks)
        M(m, "Adiantar legenda 100 ms", "sub-delay -100", enabled=self.engine.supports_tracks)

        m = mb.addMenu("E&xibir")
        M(m, "Paleta de comandos…", "palette")
        m.addSeparator()
        M(m, "Barra lateral", "sidebar-toggle", checked=self.settings["sidebar_visible"])
        M(m, "Barra de menus", "menubar-toggle", checked=self.settings["show_menubar"])
        M(m, "Modo mini", "mini-toggle", checked=self._mini_geo is not None)
        M(m, "Sempre no topo", "on-top-toggle", checked=self.settings["always_on_top"])
        m.addSeparator()
        th = m.addMenu("Tema")
        themes = theme.available()
        for fam in (theme.FAMILY_OWN, theme.FAMILY_PUBLIC, theme.FAMILY_USER):
            names = [n for n, t in themes.items() if t.get("family") == fam]
            if not names:
                continue
            sub = th if fam == theme.FAMILY_OWN else th.addMenu(fam)
            for name in names:
                tip = themes[name].get("credit", "")
                a = M(sub, name, f'theme "{name}"', checked=name == self.tokens.get("name"))
                a.setToolTip(tip)
        th.addSeparator()
        M(th, "Importar tema público… (VS Code, base16, Terminal)", "theme-import")
        M(th, "Exportar tema atual para editar", "theme-export")
        ap = m.addMenu("Aparência")
        for mode, label in (("cover", "Fundo: capa desfocada"), ("gradient", "Fundo: brilho da cor"),
                            ("image", "Fundo: papel de parede"), ("none", "Fundo: liso")):
            M(ap, label, f"backdrop {mode}", checked=self.settings["backdrop"] == mode)
        M(ap, "Escolher papel de parede…", "wallpaper")
        ap.addSeparator()
        for d, label in (("compact", "Densidade compacta"), ("normal", "Densidade normal"), ("comfortable", "Densidade confortável")):
            M(ap, label, f"density {d}", checked=self.settings["density"] == d)
        ap.addSeparator()
        M(ap, "Barra em segmentos", "set seek_style \"segments\"", checked=self.settings["seek_style"] != "continuous")
        M(ap, "Barra contínua", "set seek_style \"continuous\"", checked=self.settings["seek_style"] == "continuous")
        ap.addSeparator()
        M(ap, "Segunda cor (degradê)…", "accent2")
        M(ap, "Restaurar aparência de fábrica", "appearance-reset")
        M(m, "Aumentar interface", "ui-zoom +0.1")
        M(m, "Diminuir interface", "ui-zoom -0.1")
        M(m, "Tamanho original", "ui-zoom 1")

        m = mb.addMenu("&Ferramentas")
        M(m, "Preferências…", "preferences")
        M(m, "Editor de atalhos…", "keymap-editor")
        m.addSeparator()
        M(m, "Editar keymap.conf", "config-open keymap")
        M(m, "Editar user.qss", "config-open qss")
        M(m, "Editar settings.json", "config-open settings")
        M(m, "Abrir pasta de configuração", "config-open folder")
        M(m, "Recarregar configuração", "config-reload")
        pm = m.addMenu("Plugins")
        if self.plugin_report:
            for name, ok, _ in self.plugin_report:
                pm.addAction(("✓ " if ok else "✕ ") + name).setEnabled(False)
            pm.addSeparator()
        M(pm, "Abrir pasta de plugins", "config-open plugins")

        m = mb.addMenu("Aj&uda")
        M(m, "Atalhos de teclado", "help-keys")
        dm = m.addMenu("Documentação")
        for key, label in (("index", "Página interativa"), ("manual", "Manual"), ("comandos", "Referência de comandos"),
                           ("dicionario", "Dicionário do ReproDoctor"), ("protocolo", "Dicionário Atômico: a adoção"),
                           ("aparencia", "Guia de aparência"), ("temas", "Temas e créditos"),
                           ("personalizacao", "Personalização total"), ("instalacao", "Instalação e executável"),
                           ("arquitetura", "Arquitetura"), ("filosofia", "Filosofia")):
            M(dm, label, f"docs {key}")
        M(m, "Sobre o ReproDoctor", "about")

    # ═════════════════════════════════════════════════════════════════
    #  Eventos do motor
    # ═════════════════════════════════════════════════════════════════
    def _on_position(self, ms):
        self.pos = ms
        if not self.seek.is_dragging():
            self.seek.set_state(position=ms)
            self.lbl_pos.setText(fmt_time(ms))
        if self.show_remaining and self.duration:
            self.lbl_dur.setText("−" + fmt_time(self.duration - ms))
        a, b = self.ab
        if a is not None and b is not None and ms >= b:
            self.engine.set_position(a)
            return
        self._update_current_chapter()
        if self.sleep_mode == "chapter":
            end = self._chapter_end(self.cur_chapter)
            if end is not None and ms >= end - 150:
                self._sleep_fire()

    def _on_duration(self, d):
        self.duration = d
        self.seek.set_state(duration=d)
        self.lbl_dur.setText(fmt_time(d))
        self._fill_chapter_list()

    def _on_state(self, st):
        self.state = st
        self.b_play.set_playing(st == "playing")
        self.emit("state-changed", st)
        if getattr(self, "tray", None):
            self.tray.setToolTip(f"ReproDoctor — {'tocando' if st == 'playing' else 'pausado'}\n{self.stage.title.text()}")

    def _on_end(self):
        path = self.current_path
        self._forget_position()
        self.emit("end-reached", path)
        if self.sleep_mode == "track":
            self._sleep_fire(pause=False)
            return
        if self.settings["repeat"] == "one":
            self.play_index(self.current, start=0)
        else:
            self.next_track(auto=True)

    def _on_error(self, msg):
        self.osd(msg, "info")
        self.stage.chapter.setText(msg)
        self.view.setCurrentIndex(0)

    def _on_video(self, available):
        self.view.setCurrentIndex(1 if available else 0)
        self._update_mini_title()

    def _on_tracks(self):
        if not self.chapters:
            ch = self.engine.chapters()
            if len(ch) > 1:
                self.chapters = ch
                self._fill_chapter_list()

    # ═════════════════════════════════════════════════════════════════
    #  Fila
    # ═════════════════════════════════════════════════════════════════
    def add_paths(self, paths):
        out = []
        for p in paths:
            if is_url(p):
                out.append(p)
            elif os.path.isdir(p):
                for dp, dn, fn in os.walk(p):
                    dn.sort(key=natural_key)
                    out.extend(os.path.join(dp, f) for f in sorted(fn, key=natural_key) if ext_of(f) in MEDIA_EXT)
            elif ext_of(p) in PLAYLIST_EXT:
                out.extend(parse_playlist(p))
            elif ext_of(p) in SUB_EXT:
                if self.engine.supports_subtitle_file:
                    self.engine.add_subtitle_file(p)
                    self.osd("Legenda carregada", "check")
            elif os.path.isfile(p):
                out.append(os.path.normpath(p))
        self._add_to_playlist(out)
        return out

    def open_paths(self, paths):
        first = len(self.playlist)
        self.add_paths(paths)
        if len(self.playlist) > first:
            self.play_index(first)

    def _add_to_playlist(self, paths):
        for p in paths:
            self.playlist.append(p)
            it = QListWidgetItem()
            it.setData(Qt.UserRole, p)
            it.setToolTip(p)
            self.list.addItem(it)
        self._refresh_queue()

    def _display_name(self, p):
        return p if is_url(p) else os.path.basename(p)

    def _refresh_queue(self):
        for i in range(self.list.count()):
            it = self.list.item(i)
            cur = i == self.current
            f = it.font()
            f.setBold(cur)
            it.setFont(f)
            it.setText(f"{'▸' if cur else f'{i + 1:>2}'}   {os.path.splitext(self._display_name(self.playlist[i]))[0]}")
        n = len(self.playlist)
        self.seg_buttons[0].setText(f"Fila  {n}" if n else "Fila")
        self._filter_queue(self.filter.text())

    def _filter_queue(self, text):
        t = text.lower().strip()
        for i in range(self.list.count()):
            self.list.setRowHidden(i, bool(t) and t not in self.playlist[i].lower())

    def _on_rows_moved(self, *args):
        self.playlist = [self.list.item(i).data(Qt.UserRole) for i in range(self.list.count())]
        if self.current_path in self.playlist:
            self.current = self.playlist.index(self.current_path)
        QTimer.singleShot(0, self._refresh_queue)

    def _queue_menu(self, pos):
        m = QMenu(self)
        it = self.list.itemAt(pos)
        if it:
            row = self.list.row(it)
            m.addAction("Tocar", lambda: self.play_index(row))
            m.addAction("Mostrar na pasta", lambda: open_in_explorer(self.playlist[row]))
            m.addAction("Copiar caminho", lambda: self._copy(self.playlist[row], "Caminho copiado"))
            m.addSeparator()
        self._mi(m, "Remover selecionados", "playlist-remove")
        self._mi(m, "Limpar fila", "playlist-clear")
        m.exec_(self.list.mapToGlobal(pos))

    def _select_without_play(self, i):
        self.current = i
        self.current_path = self.playlist[i]
        self._refresh_queue()
        self._show_media_info(self.current_path)
        k = self.keys_for("play-pause")
        self.stage.chapter.setText(f"{k[0] if k else 'Espaço'} para continuar de onde parou")

    def remove_selected(self):
        rows = sorted({self.list.row(it) for it in self.list.selectedItems()}, reverse=True)
        for r in rows:
            self.list.takeItem(r)
            del self.playlist[r]
            if r == self.current:
                self.current = -1
            elif r < self.current:
                self.current -= 1
        self._refresh_queue()

    def move_selected(self, d):
        r = self.list.currentRow()
        n = r + d
        if r < 0 or not (0 <= n < len(self.playlist)):
            return
        self.playlist[r], self.playlist[n] = self.playlist[n], self.playlist[r]
        it = self.list.takeItem(r)
        self.list.insertItem(n, it)
        self.list.setCurrentRow(n)
        if self.current_path in self.playlist:
            self.current = self.playlist.index(self.current_path)
        self._refresh_queue()

    def sort_playlist(self, how):
        keyf = {"natural": lambda p: natural_key(self._display_name(p)), "name": lambda p: self._display_name(p).lower(),
                "path": lambda p: p.lower()}
        if how == "reverse":
            self.playlist.reverse()
        elif how == "random":
            random.shuffle(self.playlist)
        elif how in keyf:
            self.playlist.sort(key=keyf[how])
        else:
            raise CommandError("use natural, name, path, reverse ou random")
        items = list(self.playlist)
        self.list.clear()
        self.playlist = []
        self._add_to_playlist(items)
        if self.current_path in self.playlist:
            self.current = self.playlist.index(self.current_path)
        self._refresh_queue()
        self.osd("Fila ordenada", "list")

    def clear_playlist(self):
        self.save_position()
        self.engine.stop()
        self.playlist.clear()
        self.list.clear()
        self.current = -1
        self.current_path = None
        self.chapters = []
        self._fill_chapter_list()
        self.stage.set_welcome(self._welcome_hint())
        self.view.setCurrentIndex(0)
        self._refresh_queue()

    def _media_filter(self):
        exts = " ".join("*" + e for e in sorted(MEDIA_EXT))
        aud = " ".join("*" + e for e in AUDIO_EXT)
        vid = " ".join("*" + e for e in VIDEO_EXT)
        pls = " ".join("*" + e for e in PLAYLIST_EXT)
        return (f"Todas as mídias ({exts} {pls});;Áudio ({aud});;Vídeo ({vid});;"
                f"Playlists ({pls});;Todos os arquivos (*)")

    def _last_dir(self):
        if self.current_path and not is_url(self.current_path):
            return os.path.dirname(self.current_path)
        return os.path.expanduser("~")

    def open_files(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Abrir mídia", self._last_dir(), self._media_filter())
        if files:
            self.open_paths(files)

    def open_folder(self):
        d = QFileDialog.getExistingDirectory(self, "Abrir pasta", self._last_dir())
        if d:
            self.open_paths([d])

    def open_url(self, url=None):
        if not url:
            url, ok = QInputDialog.getText(self, "Abrir URL", "Endereço (http, https, rtsp, mms…):")
            if not ok:
                return
        url = url.strip()
        if url:
            first = len(self.playlist)
            self._add_to_playlist([url])
            self.play_index(first)

    def save_playlist(self, path=None):
        if not self.playlist:
            return
        if not path:
            path, _ = QFileDialog.getSaveFileName(self, "Salvar playlist", self._last_dir(), "Playlist M3U8 (*.m3u8)")
        if not path:
            return
        if not path.lower().endswith((".m3u8", ".m3u")):
            path += ".m3u8"
        with open(path, "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            for p in self.playlist:
                f.write(f"#EXTINF:-1,{self._display_name(p)}\n{p}\n")
        self.osd("Playlist salva", "save")

    def load_playlist(self, path=None):
        if not path:
            path, _ = QFileDialog.getOpenFileName(self, "Carregar playlist", self._last_dir(), "Playlists (*.m3u *.m3u8 *.pls)")
        if path:
            self.open_paths([path])

    def _fill_recent(self, menu):
        menu.clear()
        rec = self.settings["recent"]
        if not rec:
            menu.addAction("(vazio)").setEnabled(False)
            return
        for p in rec:
            a = menu.addAction(self._display_name(p))
            a.setToolTip(p)
            a.triggered.connect(lambda _=False, p=p: self._open_recent(p))
        menu.addSeparator()
        menu.addAction("Limpar recentes", lambda: self.settings.__setitem__("recent", []))

    def _open_recent(self, p):
        if p in self.playlist:
            self.play_index(self.playlist.index(p))
        else:
            self.open_paths([p])

    def _copy(self, text, msg):
        QApplication.clipboard().setText(text)
        self.osd(msg, "check")

    # ═════════════════════════════════════════════════════════════════
    #  Reprodução
    # ═════════════════════════════════════════════════════════════════
    def play_index(self, i, start=None):
        if not (0 <= i < len(self.playlist)):
            return
        self.save_position()
        self.current = i
        path = self.playlist[i]
        self.current_path = path
        self.pos = 0
        self.duration = 0
        self.ab = [None, None]
        self.seek.ab = (None, None)
        self.cur_chapter = -1
        self.seek.set_state(0, 0)
        self.lbl_pos.setText("00:00")
        self.lbl_dur.setText("00:00")
        self._show_media_info(path)
        if start is None:
            start = self.settings["positions"].get(path, 0) if self.settings["resume"] else 0
        if self.settings["remember_speed_per_file"] and path in self.settings["speeds"]:
            self.set_speed(self.settings["speeds"][path], quiet=True)
        self.view.setCurrentIndex(1 if ext_of(path) in VIDEO_EXT else 0)
        self.engine.set_rate(self.speed)
        self.engine.load(path, start)
        if start:
            self.osd(f"Retomando de {fmt_time(start)}", "clock")
        self._refresh_queue()
        self.list.scrollToItem(self.list.item(i))
        self._fill_bookmarks()
        self.setWindowTitle(f"{self._display_name(path)} — {APP_NAME}")
        rec = [p for p in self.settings["recent"] if p != path]
        self.settings["recent"] = [path] + rec[:19]
        self._update_mini_title()
        self.emit("track-changed", path)

    def _show_media_info(self, path):
        info = {}
        if not is_url(path) and ext_of(path) in MP4_FAMILY and os.path.isfile(path):
            info = read_mp4_info(path)
        self.chapters = info.get("chapters") or []
        self.cur_chapter = -1
        self._fill_chapter_list()
        title = info.get("title") or os.path.splitext(self._display_name(path))[0]
        sub = " — ".join(x for x in (info.get("artist"), info.get("album")) if x)
        if not sub and not is_url(path):
            sub = os.path.basename(os.path.dirname(path))
        pix = None
        if info.get("cover"):
            pix = QPixmap()
            pix.loadFromData(info["cover"])
        if (pix is None or pix.isNull()) and not is_url(path):
            d = os.path.dirname(path)
            for name in ("cover", "folder", "front", "capa", "album"):
                for e in (".jpg", ".jpeg", ".png"):
                    fp = os.path.join(d, name + e)
                    if os.path.isfile(fp):
                        pix = QPixmap(fp)
                        break
                if pix is not None and not pix.isNull():
                    break
        ext = ext_of(path).lstrip(".").upper() or "STREAM"
        kicker = "AUDIOLIVRO" if ext == "M4B" else ext
        if self.chapters:
            kicker += f"  ·  {len(self.chapters)} CAPÍTULOS"
        self.stage.set_media(title, sub, pix, kicker)
        self.stage.chapter.setText("")

    def _update_mini_title(self):
        visible = self._mini_geo is not None or self.view.currentIndex() == 1
        self.mini_title.setVisible(visible and bool(self.current_path))
        if self.current_path:
            t = self.stage.title.text()
            ch = self.stage.chapter.text()
            self.mini_title.setText(t + (f"   ·   {ch}" if ch else ""))

    def toggle_play(self):
        if self.state == "playing":
            self.engine.pause()
        elif self.state == "paused":
            self.engine.play()
        elif 0 <= self.current < len(self.playlist):
            if self.engine.duration() > 0 and self.current_path:
                self.engine.play()
            else:
                self.play_index(self.current)
        elif self.playlist:
            self.play_index(0)
        else:
            self.open_files()

    def stop(self):
        self.save_position()
        self.engine.stop()
        self.seek.set_state(position=0)
        self.lbl_pos.setText("00:00")

    def next_track(self, auto=False):
        if not self.playlist:
            return
        if self.settings["shuffle"] and len(self.playlist) > 1:
            self.shuffle_history.append(self.current)
            self.play_index(random.choice([i for i in range(len(self.playlist)) if i != self.current]))
            return
        n = self.current + 1
        if n >= len(self.playlist):
            if self.settings["repeat"] == "all" or not auto:
                n = 0
            else:
                self.osd("Fim da fila", "check")
                return
        self.play_index(n, start=0 if auto else None)

    def prev_track(self):
        if not self.playlist:
            return
        if self.pos > 5000:
            self.seek_to(0)
        elif self.settings["shuffle"] and self.shuffle_history:
            self.play_index(self.shuffle_history.pop())
        else:
            self.play_index((self.current - 1) % len(self.playlist))

    def seek_to(self, ms):
        if self.duration > 0:
            ms = min(ms, self.duration - 300)
        ms = max(0, int(ms))
        self.engine.set_position(ms)
        self.pos = ms
        self._on_position(ms)

    def skip(self, seconds):
        self.seek_to(self.pos + int(seconds * 1000))

    def cmd_seek_to(self, text):
        ms, rel = parse_time(text, self.duration)
        self.seek_to(self.pos + ms if rel else ms)

    def goto_time(self):
        txt, ok = QInputDialog.getText(self, "Ir para", "Tempo (hh:mm:ss, mm:ss, segundos ou %):", text=fmt_time(self.pos))
        if ok and txt.strip():
            self.run_command(f"seek-to {txt.strip()}")

    def cycle_ab(self):
        a, b = self.ab
        if a is None:
            self.ab = [self.pos, None]
            msg = f"A-B · ponto A em {fmt_time(self.pos)}"
        elif b is None and self.pos > a:
            self.ab = [a, self.pos]
            msg = f"A-B · repetindo {fmt_time(a)} → {fmt_time(self.pos)}"
        else:
            self.ab = [None, None]
            msg = "A-B · desligado"
        self.seek.ab = tuple(self.ab)
        self.seek.update()
        self.osd(msg, "ab")

    # ── capítulos ───────────────────────────────────────────────────
    def _fill_chapter_list(self):
        self.chap_list.clear()
        for i, (ms, title) in enumerate(self.chapters):
            self.chap_list.addItem(f"{i + 1:>3}    {title}    ·  {fmt_time(ms)}")
        self.seek.chapters = list(self.chapters)
        self.seek.update()
        self.seg_buttons[1].setText(f"Capítulos  {len(self.chapters)}" if self.chapters else "Capítulos")

    def _chapter_index_at(self, ms):
        idx = -1
        for i, (start, _) in enumerate(self.chapters):
            if start <= ms + 50:
                idx = i
            else:
                break
        return idx

    def _chapter_end(self, idx):
        if not (0 <= idx < len(self.chapters)):
            return None
        if idx + 1 < len(self.chapters):
            return self.chapters[idx + 1][0]
        return self.duration or None

    def _update_current_chapter(self):
        if not self.chapters:
            return
        idx = self._chapter_index_at(self.pos)
        if idx != self.cur_chapter:
            self.cur_chapter = idx
            if idx >= 0:
                self.chap_list.setCurrentRow(idx)
                self.stage.chapter.setText(f"Capítulo {idx + 1} de {len(self.chapters)}  ·  {self.chapters[idx][1]}")
                self._update_mini_title()

    def goto_chapter(self, idx):
        if 0 <= idx < len(self.chapters):
            self.seek_to(self.chapters[idx][0])
            if self.state != "playing":
                self.engine.play()

    def next_chapter(self):
        if not self.chapters:
            return self.osd("Esta mídia não tem capítulos", "chapters")
        idx = self._chapter_index_at(self.pos)
        if idx + 1 < len(self.chapters):
            self.goto_chapter(idx + 1)

    def prev_chapter(self):
        if not self.chapters:
            return self.osd("Esta mídia não tem capítulos", "chapters")
        idx = self._chapter_index_at(self.pos)
        if idx >= 0 and self.pos - self.chapters[idx][0] > 3000 * max(1.0, self.speed):
            self.goto_chapter(idx)
        else:
            self.goto_chapter(max(0, idx - 1))

    # ── marcadores ──────────────────────────────────────────────────
    def _bookmarks(self):
        return self.settings["bookmarks"].get(self.current_path or "", [])

    def _fill_bookmarks(self):
        self.bm_list.clear()
        for ms, label in self._bookmarks():
            it = QListWidgetItem(f"{fmt_time(ms)}    {label}")
            it.setData(Qt.UserRole, ms)
            self.bm_list.addItem(it)
        self.seek.bookmarks = [ms for ms, _ in self._bookmarks()]
        self.seek.update()
        n = len(self._bookmarks())
        self.seg_buttons[2].setText(f"Marcadores  {n}" if n else "Marcadores")

    def add_bookmark(self, label=None):
        if not self.current_path:
            return
        if label is None:
            default = self.chapters[self.cur_chapter][1] if 0 <= self.cur_chapter < len(self.chapters) else "Marcador"
            label, ok = QInputDialog.getText(self, "Marcador", f"Descrição em {fmt_time(self.pos)}:", text=default)
            if not ok:
                return
        bms = self.settings["bookmarks"].setdefault(self.current_path, [])
        bms.append([self.pos, label])
        bms.sort(key=lambda x: x[0])
        self._fill_bookmarks()
        self.osd(f"Marcador em {fmt_time(self.pos)}", "bookmark")

    def remove_bookmark(self):
        r = self.bm_list.currentRow()
        bms = self._bookmarks()
        if 0 <= r < len(bms):
            del bms[r]
            if not bms:
                self.settings["bookmarks"].pop(self.current_path, None)
            self._fill_bookmarks()

    def jump_bookmark(self, d):
        marks = [ms for ms, _ in self._bookmarks()]
        if not marks:
            return self.osd("Sem marcadores neste arquivo", "bookmark")
        if d > 0:
            nxt = [m for m in marks if m > self.pos + 1000]
            target = nxt[0] if nxt else marks[0]
        else:
            prv = [m for m in marks if m < self.pos - 2000]
            target = prv[-1] if prv else marks[-1]
        self.seek_to(target)

    # ═════════════════════════════════════════════════════════════════
    #  Velocidade
    # ═════════════════════════════════════════════════════════════════
    def set_speed(self, v, quiet=False):
        v = round(min(SPEED_MAX, max(SPEED_MIN, float(v))), 2)
        self.speed = v
        self.engine.set_rate(v)
        self._update_speed_ui()
        if self.settings["remember_speed_per_file"] and self.current_path:
            self.settings["speeds"][self.current_path] = v
        if not quiet:
            self.osd(f"Velocidade  {fmt_speed(v)}", "gauge")
        self.emit("speed-changed", v)

    def cmd_speed_cycle(self, a):
        vals = [float(x) for x in a] or self.settings["speed_presets"]
        nxt = next((v for v in vals if v > self.speed + 1e-6), vals[0])
        self.set_speed(nxt)

    def custom_speed(self):
        v, ok = QInputDialog.getDouble(self, "Velocidade", f"Velocidade ({SPEED_MIN}–{SPEED_MAX}):",
                                       self.speed, SPEED_MIN, SPEED_MAX, 2)
        if ok:
            self.set_speed(v)

    def _update_speed_ui(self):
        self.p_speed.setText(fmt_speed(self.speed))
        self.p_speed.set_active(abs(self.speed - 1.0) > 1e-6)

    def _fill_speed_menu(self):
        m = self.speed_menu
        m.clear()
        panel = QWidget()
        panel.setMinimumWidth(300)
        v = QVBoxLayout(panel)
        v.setContentsMargins(14, 12, 14, 10)
        v.setSpacing(10)
        v.addWidget(section_label("Velocidade"))
        big = QLabel(fmt_speed(self.speed))
        big.setObjectName("Display")
        v.addWidget(big)
        row = QHBoxLayout()
        minus = IconButton("minus", "Mais devagar", 16)
        plus = IconButton("plus", "Mais rápido", 16)
        sl = QSlider(Qt.Horizontal)
        sl.setRange(int(SPEED_MIN * 100), int(SPEED_MAX * 100))
        sl.setValue(int(round(self.speed * 100)))

        def moved(val):
            val = round(val / 5) * 5 / 100
            big.setText(fmt_speed(val))
            self.set_speed(val, quiet=True)
        sl.valueChanged.connect(moved)
        minus.clicked.connect(lambda: (self.run_command("speed-step -1"), sl.setValue(int(round(self.speed * 100)))))
        plus.clicked.connect(lambda: (self.run_command("speed-step +1"), sl.setValue(int(round(self.speed * 100)))))
        row.addWidget(minus)
        row.addWidget(sl, 1)
        row.addWidget(plus)
        v.addLayout(row)
        presets = [(fmt_speed(x), x) for x in self.settings["speed_presets"]]
        v.addWidget(chip_grid(presets, 5, lambda x: (self.set_speed(x), m.close()),
                              current=next((x for _, x in presets if abs(x - self.speed) < 1e-6), None)))
        foot = QHBoxLayout()
        d = self.settings["default_speed"]
        reset = QToolButton()
        reset.setText(f"Padrão {fmt_speed(d)}")
        reset.clicked.connect(lambda: (self.run_command("speed-reset"), m.close()))
        custom = QToolButton()
        custom.setText("Personalizada…")
        custom.clicked.connect(lambda: (m.close(), self.run_command("speed-dialog")))
        foot.addWidget(reset)
        foot.addStretch(1)
        foot.addWidget(custom)
        v.addLayout(foot)
        wa = QWidgetAction(m)
        wa.setDefaultWidget(panel)
        m.addAction(wa)

    def _fill_speed_list(self, menu):
        menu.clear()
        for x in self.settings["speed_presets"]:
            self._mi(menu, fmt_speed(x), f"speed {x}", checked=abs(x - self.speed) < 1e-6)
        menu.addSeparator()
        self._mi(menu, "Mais rápido", "speed-step +1")
        self._mi(menu, "Mais devagar", "speed-step -1")
        self._mi(menu, f"Padrão ({fmt_speed(self.settings['default_speed'])})", "speed-reset")
        self._mi(menu, "Personalizada…", "speed-dialog")

    # ═════════════════════════════════════════════════════════════════
    #  Volume
    # ═════════════════════════════════════════════════════════════════
    def set_volume(self, v, osd=False):
        self.volume = int(min(self.engine.max_volume, max(0, v)))
        if self.sleep_base_volume is not None:
            self.sleep_base_volume = self.volume
        self.engine.set_volume(self.volume)
        self.settings["volume"] = self.volume
        self._update_volume_ui()
        if osd:
            self.osd(f"Volume  {self.volume}%", "volume-2")

    def toggle_mute(self):
        self.muted = not self.muted
        self.engine.set_muted(self.muted)
        self.settings["muted"] = self.muted
        self._update_volume_ui()
        self.osd("Mudo" if self.muted else f"Volume  {self.volume}%", "mute" if self.muted else "volume-2")

    def _update_volume_ui(self):
        self.vol.blockSignals(True)
        self.vol.setValue(self.volume)
        self.vol.blockSignals(False)
        self.vol.setToolTip(f"Volume {self.volume}%")
        name = "mute" if self.muted or self.volume == 0 else ("volume-1" if self.volume < 50 else "volume-2")
        self.b_mute.set_icon_name(name)

    # ═════════════════════════════════════════════════════════════════
    #  Modos
    # ═════════════════════════════════════════════════════════════════
    def set_repeat(self, mode):
        order = ["off", "all", "one"]
        if mode == "cycle":
            mode = order[(order.index(self.settings["repeat"]) + 1) % 3]
        if mode not in order:
            raise CommandError("use off, all, one ou cycle")
        self.settings["repeat"] = mode
        self._update_mode_ui()
        self.osd({"off": "Repetição desligada", "all": "Repetir toda a fila", "one": "Repetir faixa atual"}[mode],
                 "repeat-one" if mode == "one" else "repeat")

    def set_shuffle(self, on=None):
        self.settings["shuffle"] = (not self.settings["shuffle"]) if on is None else bool(on)
        self._update_mode_ui()
        self.osd("Aleatório ligado" if self.settings["shuffle"] else "Aleatório desligado", "shuffle")

    def _update_mode_ui(self):
        rep = self.settings["repeat"]
        self.b_repeat.set_icon_name("repeat-one" if rep == "one" else "repeat")
        self.b_repeat.role = "fg" if rep == "off" else "accent"
        self.b_repeat.refresh_icon()
        self.b_shuffle.setChecked(self.settings["shuffle"])
        self.b_side.setChecked(self.settings["sidebar_visible"])

    # ═════════════════════════════════════════════════════════════════
    #  Timer de suspensão
    # ═════════════════════════════════════════════════════════════════
    def _fill_sleep_menu(self):
        m = self.sleep_menu
        m.clear()
        panel = QWidget()
        panel.setMinimumWidth(320)
        v = QVBoxLayout(panel)
        v.setContentsMargins(14, 12, 14, 10)
        v.setSpacing(10)
        v.addWidget(section_label("Timer de suspensão"))
        state = QLabel(f"Pausa em {self._sleep_label()}" if self.sleep_mode else "Desligado")
        state.setObjectName("H2")
        v.addWidget(state)
        mins = [(f"{x} min" if x < 60 else f"{x // 60} h" + (f" {x % 60}" if x % 60 else ""), x)
                for x in self.settings["sleep_presets"]]
        v.addWidget(chip_grid(mins, 3, lambda x: (self.run_command(f"sleep {x}"), m.close())))
        v.addWidget(chip_grid([("Fim da faixa", "track"), ("Fim do capítulo", "chapter")], 2,
                              lambda x: (self.run_command(f"sleep-end-{x}"), m.close())))
        foot = QHBoxLayout()
        for text, line in (("Às…", None), ("Personalizado…", "sleep-dialog")):
            b = QToolButton()
            b.setText(text)
            if line:
                b.clicked.connect(lambda _=False, l=line: (m.close(), self.run_command(l)))
            else:
                b.clicked.connect(lambda: (m.close(), self._sleep_at_dialog()))
            foot.addWidget(b)
        foot.addStretch(1)
        if self.sleep_mode:
            for text, line in (("+5 min", "sleep-extend 5"), ("Desligar", "sleep-off")):
                b = QToolButton()
                b.setText(text)
                b.clicked.connect(lambda _=False, l=line: (self.run_command(l), m.close()))
                foot.addWidget(b)
        v.addLayout(foot)
        wa = QWidgetAction(m)
        wa.setDefaultWidget(panel)
        m.addAction(wa)
        m.addSeparator()
        fade = m.addAction(f"Diminuir volume nos últimos {self.settings['sleep_fade_seconds']} s")
        fade.setCheckable(True)
        fade.setChecked(self.settings["sleep_fade"])
        fade.toggled.connect(lambda on: self.settings.__setitem__("sleep_fade", on))

    def _fill_sleep_list(self, menu):
        menu.clear()
        for x in self.settings["sleep_presets"]:
            self._mi(menu, f"{x} minutos", f"sleep {x}")
        menu.addSeparator()
        self._mi(menu, "Fim da faixa", "sleep-end-track")
        self._mi(menu, "Fim do capítulo", "sleep-end-chapter", enabled=bool(self.chapters))
        self._mi(menu, "Personalizado…", "sleep-dialog")
        menu.addSeparator()
        self._mi(menu, "Estender +5 min", "sleep-extend 5", enabled=bool(self.sleep_mode))
        self._mi(menu, "Desligar", "sleep-off", enabled=bool(self.sleep_mode))

    def sleep_start_minutes(self, mins, wall=False):
        self._sleep_restore_volume()
        self.sleep_mode = "time"
        self.sleep_wall = wall
        self.sleep_remaining = int(mins * 60)
        if not wall:
            self.settings["sleep_last_minutes"] = mins
        self._update_sleep_ui()
        self.osd(f"Timer  {fmt_time(self.sleep_remaining * 1000)}", "moon")

    def sleep_at(self, hhmm):
        h, m = (int(x) for x in hhmm.replace("h", ":").split(":")[:2])
        now = time.localtime()
        target = time.mktime((now.tm_year, now.tm_mon, now.tm_mday, h, m, 0, 0, 0, -1))
        if target <= time.time():
            target += 86400
        self.sleep_start_minutes((target - time.time()) / 60, wall=True)
        self.osd(f"Timer  às {h:02d}:{m:02d}", "moon")

    def _sleep_at_dialog(self):
        txt, ok = QInputDialog.getText(self, "Timer", "Pausar às (hh:mm):", text=time.strftime("%H:%M", time.localtime(time.time() + 1800)))
        if ok and txt.strip():
            self.run_command(f"sleep-at {txt.strip()}")

    def sleep_custom(self):
        mins, ok = QInputDialog.getInt(self, "Timer de suspensão", "Minutos:",
                                       int(self.settings["sleep_last_minutes"]), 1, 1440)
        if ok:
            self.sleep_start_minutes(mins)

    def _sleep_start_mode(self, mode):
        if mode == "chapter" and not self.chapters:
            return self.osd("Esta mídia não tem capítulos", "chapters")
        self._sleep_restore_volume()
        self.sleep_mode = mode
        self._update_sleep_ui()
        self.osd(f"Timer  {self._sleep_label()}", "moon")

    def sleep_cancel(self):
        self._sleep_restore_volume()
        self.sleep_mode = None
        self._update_sleep_ui()
        self.osd("Timer desligado", "moon")

    def toggle_sleep(self):
        if self.sleep_mode:
            self.sleep_cancel()
        else:
            self.sleep_start_minutes(self.settings["sleep_last_minutes"])

    def sleep_extend(self, mins):
        self._sleep_restore_volume()
        if self.sleep_mode == "time":
            self.sleep_remaining += int(mins * 60)
            self._update_sleep_ui()
            self.osd(f"Timer  {fmt_time(self.sleep_remaining * 1000)}", "moon")
        else:
            self.sleep_start_minutes(mins)

    def _sleep_remaining_real(self):
        if self.sleep_mode == "time":
            return self.sleep_remaining
        if self.sleep_mode == "track" and self.duration > 0:
            return (self.duration - self.pos) / 1000 / max(self.speed, 0.01)
        if self.sleep_mode == "chapter":
            end = self._chapter_end(self.cur_chapter)
            if end is not None:
                return (end - self.pos) / 1000 / max(self.speed, 0.01)
        return None

    def _sleep_label(self):
        if self.sleep_mode == "time":
            return fmt_time(self.sleep_remaining * 1000)
        if self.sleep_mode == "track":
            return "fim da faixa"
        if self.sleep_mode == "chapter":
            return "fim do capítulo"
        return ""

    def _update_sleep_ui(self):
        if self.sleep_mode:
            rem = self._sleep_remaining_real()
            if self.sleep_mode == "time":
                txt = self._sleep_label()
            else:
                txt = ("Faixa" if self.sleep_mode == "track" else "Capítulo") + (f" · {fmt_time(rem * 1000)}" if rem else "")
            self.p_sleep.setText(txt)
            self.p_sleep.set_active(True)
        else:
            self.p_sleep.setText("Timer")
            self.p_sleep.set_active(False)

    def _sleep_tick(self):
        if not self.sleep_mode:
            return
        counts = self.state == "playing" or self.sleep_wall or self.settings["sleep_counts_while_paused"]
        if self.sleep_mode == "time" and counts:
            self.sleep_remaining -= 1
        rem = self._sleep_remaining_real()
        fs = self.settings["sleep_fade_seconds"]
        if self.settings["sleep_fade"] and rem is not None and rem <= fs and self.state == "playing":
            if self.sleep_base_volume is None:
                self.sleep_base_volume = self.volume
            self.engine.set_volume(int(self.sleep_base_volume * max(0.0, rem) / fs))
        if self.sleep_mode == "time" and self.sleep_remaining <= 0:
            self._sleep_fire()
            return
        self._update_sleep_ui()

    def _sleep_restore_volume(self):
        if self.sleep_base_volume is not None:
            self.engine.set_volume(self.sleep_base_volume)
            self.sleep_base_volume = None

    def _sleep_fire(self, pause=True):
        if pause:
            self.engine.pause()
        self._sleep_restore_volume()
        self.sleep_mode = None
        self.save_position()
        self.settings.save()
        self._update_sleep_ui()
        self.osd(f"Boa noite · pausado às {time.strftime('%H:%M')}", "moon")
        self.emit("sleep-fired")

    # ═════════════════════════════════════════════════════════════════
    #  Vídeo, faixas, equalizador
    # ═════════════════════════════════════════════════════════════════
    def _need_vlc(self):
        if not self.engine.supports_tracks:
            self.osd("Recurso do motor VLC — instale o VLC 64 bits", "info")
            return True
        return False

    def _fill_tracks(self, menu, kind):
        menu.clear()
        tracks = self.engine.audio_tracks() if kind == "audio" else self.engine.subtitle_tracks()
        if not tracks:
            menu.addAction("(nenhuma)" if self.engine.supports_tracks else "(requer motor VLC)").setEnabled(False)
            return
        cur = self.engine.current_audio_track() if kind == "audio" else self.engine.current_subtitle()
        for tid, name in tracks:
            a = menu.addAction(name)
            a.setCheckable(True)
            a.setChecked(tid == cur)
            setter = self.engine.set_audio_track if kind == "audio" else self.engine.set_subtitle
            a.triggered.connect(lambda _=False, t=tid, s=setter: s(t))

    def _cycle_track(self, kind):
        if self._need_vlc():
            return
        tracks = self.engine.audio_tracks() if kind == "audio" else self.engine.subtitle_tracks()
        if not tracks:
            return self.osd("Nenhuma faixa disponível", "info")
        cur = self.engine.current_audio_track() if kind == "audio" else self.engine.current_subtitle()
        ids = [t for t, _ in tracks]
        i = (ids.index(cur) + 1) % len(ids) if cur in ids else 0
        (self.engine.set_audio_track if kind == "audio" else self.engine.set_subtitle)(ids[i])
        self.osd(("Áudio: " if kind == "audio" else "Legenda: ") + tracks[i][1], "list")

    def _delay(self, kind, ms):
        if self._need_vlc():
            return
        v = (self.engine.adjust_audio_delay if kind == "audio" else self.engine.adjust_subtitle_delay)(ms)
        self.osd(f"Atraso {'do áudio' if kind == 'audio' else 'da legenda'}: {v} ms", "clock")

    def set_aspect(self, ratio):
        if self._need_vlc():
            return
        if ratio is None:
            self.aspect_index = (self.aspect_index + 1) % len(ASPECTS)
            ratio = ASPECTS[self.aspect_index]
        ratio = "" if ratio == "reset" else ratio
        self.engine.set_aspect(ratio)
        self.osd(f"Proporção: {ratio or 'automática'}", "expand")

    def _fill_eq(self, menu):
        menu.clear()
        presets = self.engine.equalizer_presets()
        if not presets:
            menu.addAction("(requer motor VLC)").setEnabled(False)
            return
        self._mi(menu, "Desligado", "equalizer off", checked=self.eq_index < 0)
        for i, name in enumerate(presets):
            self._mi(menu, name, f"equalizer {i}", checked=i == self.eq_index)

    def _set_eq(self, i):
        if self._need_vlc():
            return
        self.eq_index = i
        self.engine.set_equalizer_preset(i)
        self.osd("Equalizador " + ("desligado" if i < 0 else self.engine.equalizer_presets()[i]), "sliders")

    def load_subtitle(self, path=None):
        if not self.engine.supports_subtitle_file:
            return self._need_vlc()
        if not path:
            exts = " ".join("*" + e for e in SUB_EXT)
            path, _ = QFileDialog.getOpenFileName(self, "Carregar legenda", self._last_dir(), f"Legendas ({exts})")
        if path:
            self.engine.add_subtitle_file(path)

    def snapshot(self):
        if self.view.currentIndex() != 1:
            return self.osd("Nada para capturar: não há vídeo", "info")
        d = os.path.join(os.path.expanduser("~"), "Pictures")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, f"ReproDoctor_{time.strftime('%Y%m%d_%H%M%S')}.png")
        if self.engine.snapshot(path):
            self.osd("Imagem salva em Imagens", "check")

    # ═════════════════════════════════════════════════════════════════
    #  Janela: tela cheia, mini, topo, lateral, temas
    # ═════════════════════════════════════════════════════════════════
    def toggle_fullscreen(self):
        if self.isFullScreen():
            return self.exit_fullscreen()
        self._was_max = self.isMaximized()
        self.menuBar().hide()
        self.sidebar.hide()
        self.statusBar().hide()
        self.showFullScreen()
        self.idle.start()

    def exit_fullscreen(self):
        if self._mini_geo is not None and not self.isFullScreen():
            return self.toggle_mini()
        if not self.isFullScreen():
            self.stage.setFocus()   # Esc devolve o teclado aos atalhos
            return
        self.transport.show()
        self.menuBar().setVisible(self.settings["show_menubar"])
        self.sidebar.setVisible(self.settings["sidebar_visible"])
        self.statusBar().show()
        self.showMaximized() if self._was_max else self.showNormal()

    def _hide_chrome_if_fullscreen(self):
        if self.isFullScreen() and self.view.currentIndex() == 1 and self.state == "playing":
            self.transport.hide()
            QApplication.setOverrideCursor(Qt.BlankCursor)

    def toggle_sidebar(self):
        self.settings["sidebar_visible"] = not self.settings["sidebar_visible"]
        self.sidebar.setVisible(self.settings["sidebar_visible"])
        self._update_mode_ui()

    def toggle_menubar(self):
        self.settings["show_menubar"] = not self.settings["show_menubar"]
        self.menuBar().setVisible(self.settings["show_menubar"])
        if not self.settings["show_menubar"]:
            k = self.keys_for("menubar-toggle")
            self.osd(f"Menus ocultos · {k[0] if k else 'F10'} traz de volta", "info")

    def toggle_mini(self):
        if self.isFullScreen():
            self.exit_fullscreen()
        if self._mini_geo is None:
            self._mini_geo = bytes(self.saveGeometry())
            self.splitter.hide()
            self.menuBar().hide()
            self.statusBar().hide()
            self._update_mini_title()
            self.setMinimumSize(0, 0)
            QTimer.singleShot(0, lambda: self.resize(640, self.centralWidget().sizeHint().height()))
        else:
            geo, self._mini_geo = self._mini_geo, None
            self.splitter.show()
            self.menuBar().setVisible(self.settings["show_menubar"])
            self.statusBar().show()
            self.restoreGeometry(geo)
            self._update_mini_title()

    def toggle_on_top(self):
        on = not self.settings["always_on_top"]
        self.settings["always_on_top"] = on
        self.setWindowFlag(Qt.WindowStaysOnTopHint, on)
        self.show()
        self.osd("Sempre no topo" if on else "Janela normal", "pin")

    def set_theme(self, name):
        name = name.strip().strip('"')
        themes = theme.available()
        match = next((n for n in themes if n.lower() == name.lower()), None)
        if not match:
            raise CommandError("temas: " + ", ".join(themes))
        self.settings["theme"] = match
        self.apply_settings()
        self.osd(f"Tema  {match}", "droplet")

    def cycle_theme(self):
        names = list(theme.available())
        cur = self.settings["theme"]
        self.set_theme(names[(names.index(cur) + 1) % len(names)] if cur in names else names[0])

    def set_accent(self, value):
        if value in ("reset", "auto", ""):
            self.settings["accent"] = ""
        else:
            if not re.fullmatch(r"#?[0-9a-fA-F]{6}", value):
                raise CommandError("use #rrggbb ou reset")
            self.settings["accent"] = "#" + value.lstrip("#")
        self.apply_settings()
        self.osd("Cor de destaque atualizada", "droplet")

    def _appearance(self, key, value, allowed=None):
        if allowed is not None and value not in allowed:
            raise CommandError(f"valores aceitos: {', '.join(map(str, allowed)) if not isinstance(allowed, range) else f'{allowed.start}–{allowed.stop - 1}'}")
        self.settings[key] = value
        self.apply_settings()
        self.osd(f"{key.replace('_', ' ')}  ·  {value}", "droplet")

    def set_wallpaper(self, path=None):
        if path is None:
            path, _ = QFileDialog.getOpenFileName(self, "Papel de parede do palco", os.path.expanduser("~"),
                                                  "Imagens (*.png *.jpg *.jpeg *.webp *.bmp *.gif)")
            if not path:
                return
        if path.lower() == "none":
            self.settings["backdrop_image"] = ""
            self.settings["backdrop"] = "cover"
        else:
            if not os.path.isfile(path):
                raise CommandError(f"imagem não encontrada: {path}")
            self.settings["backdrop_image"] = os.path.abspath(path)
            self.settings["backdrop"] = "image"
        self.apply_settings()
        self.osd("Papel de parede aplicado" if self.settings["backdrop"] == "image" else "Papel de parede removido", "droplet")

    def set_accent2(self, value=None):
        if value is None:
            from PyQt5.QtWidgets import QColorDialog
            from PyQt5.QtGui import QColor
            c = QColorDialog.getColor(QColor(self.tokens.get("accent2") or self.tokens["accent"]), self, "Segunda cor")
            if not c.isValid():
                return
            value = c.name()
        if value in ("reset", "auto", ""):
            self.settings["accent2"] = ""
        elif re.fullmatch(r"#?[0-9a-fA-F]{6}", value):
            self.settings["accent2"] = "#" + value.lstrip("#")
        else:
            raise CommandError("use #rrggbb ou reset")
        self.apply_settings()
        self.osd("Degradê " + (self.settings["accent2"] or "do tema"), "droplet")

    def appearance_reset(self):
        from ..settings import DEFAULTS
        for k in ("accent", "accent2", "radius", "density", "icon_stroke", "backdrop", "backdrop_image",
                  "backdrop_opacity", "backdrop_blur", "glow", "window_opacity", "seek_style", "seek_height",
                  "cover_max", "title_scale", "ui_scale", "font_family", "display_font"):
            self.settings[k] = DEFAULTS[k]
        self.apply_settings()
        self.osd("Aparência de fábrica restaurada", "droplet")

    def import_theme(self, path=None):
        if path is None:
            path, _ = QFileDialog.getOpenFileName(
                self, "Importar tema público", os.path.expanduser("~"),
                "Temas (*.json *.yaml *.yml *.jsonc);;Todos os arquivos (*)")
            if not path:
                return
        try:
            name = theme.import_file(path)
        except (OSError, ValueError, KeyError) as e:
            raise CommandError(f"não consegui importar: {e}")
        self.settings["theme"] = name
        self.apply_settings()
        self.osd(f"Tema importado  ·  {name}", "droplet")

    def open_docs(self, which="index"):
        import sys
        names = {"index": "index.html", "manual": "MANUAL.md", "comandos": "COMANDOS.md", "temas": "TEMAS.md",
                 "aparencia": "APARENCIA.md", "personalizacao": "PERSONALIZACAO.md", "instalacao": "INSTALACAO.md",
                 "arquitetura": "ARQUITETURA.md", "filosofia": "FILOSOFIA.md", "prompt": "PROMPT.md",
                 "dicionario": "DICIONARIO.md", "protocolo": "DICIONARIO-ATOMICO.md"}
        fn = names.get(which.lower())
        if not fn:
            raise CommandError("use " + "|".join(names))
        bases = [os.path.join(app_dir(), "docs"), os.path.join(getattr(sys, "_MEIPASS", app_dir()), "docs")]
        local = next((os.path.join(b, fn) for b in bases if os.path.exists(os.path.join(b, fn))), None)
        if local:
            QDesktopServices.openUrl(QUrl.fromLocalFile(local))
        elif fn == "index.html":
            QDesktopServices.openUrl(QUrl("https://brazilianfood.github.io/ReproDoctor/"))
        else:
            QDesktopServices.openUrl(QUrl(f"https://github.com/BrazilianFood/ReproDoctor/blob/main/docs/{fn}"))

    def dictionary(self, term=""):
        """Documentar é viver: o programa explica qualquer parte de si mesmo."""
        if not term.strip():
            return self.open_docs("dicionario")
        from .. import dicionario
        items = dicionario.collect(self.commands.all(include_hidden=True), keymap.default_entries())
        hit = dicionario.find(items, term)
        if not hit:
            raise CommandError(f"nada no dicionário para “{term}”")
        text = f"{hit['nome']}  ·  {dicionario.plain(hit['resumo'])}"
        self.statusBar().showMessage(text, 12000)
        if self.isVisible():
            self.toast.show_message(text, "info", max(4000, 45 * len(text)))

    def ui_zoom(self, value):
        cur = float(self.settings["ui_scale"])
        v = cur + float(value) if value[:1] in "+-" else float(value)
        self.settings["ui_scale"] = round(min(2.0, max(0.7, v)), 2)
        self.apply_settings()
        self.osd(f"Interface  {int(self.settings['ui_scale'] * 100)}%", "expand")

    def config_open(self, what):
        targets = {"folder": user_dir(), "keymap": keymap.path(), "qss": theme.user_qss_path(),
                   "settings": user_path("settings.json"), "themes": theme.themes_dir(),
                   "plugins": plugins.plugins_dir()}
        p = targets.get(what)
        if p is None:
            raise CommandError("use " + "|".join(targets))
        if what == "settings":
            self.settings.save()
        (edit_text_file if os.path.isfile(p) else open_in_explorer)(p)

    def config_reload(self):
        try:
            from ..settings import Settings as S
            fresh = S(self.settings.path)
            for k in ("theme", "accent", "ui_scale", "font_family", "display_font", "osd", "osd_ms",
                      "skip_back", "skip_forward", "speed_step", "volume_step", "speed_presets",
                      "sleep_presets", "sleep_fade", "sleep_fade_seconds", "default_speed"):
                self.settings[k] = fresh.get(k, self.settings.get(k))
        except Exception:
            pass
        self.apply_settings()
        self.reload_keymap()
        if self.settings["plugins_enabled"]:
            self.plugin_report = plugins.load_all(self)
            self.build_menus()
        self.osd("Configuração recarregada", "check")

    def _toggle_remaining(self):
        self.show_remaining = not self.show_remaining
        self.lbl_dur.setText(("−" + fmt_time(self.duration - self.pos)) if self.show_remaining else fmt_time(self.duration))

    # ═════════════════════════════════════════════════════════════════
    #  Diálogos
    # ═════════════════════════════════════════════════════════════════
    def open_palette(self):
        from .palette import CommandPalette
        CommandPalette(self).exec_()

    def keymap_editor(self):
        from .keymap_editor import KeymapEditor
        KeymapEditor(self).exec_()

    def preferences(self):
        from .preferences import PreferencesDialog
        dlg = PreferencesDialog(self)
        if dlg.exec_():
            dlg.apply()
            self.settings.save()
            self.apply_settings()
            self.osd("Preferências aplicadas", "check")

    def show_info(self):
        if not self.current_path:
            return self.osd("Nada tocando", "info")
        self.osd(f"{self.stage.title.text()}  ·  {fmt_time(self.pos)} / {fmt_time(self.duration)}  ·  "
                 f"{fmt_speed(self.speed)}  ·  {self.engine.name.split(' ')[0]}", "info")

    def show_shortcuts(self):
        groups = {}
        for key, line in self.bindings:
            first = line.split()[0] if line.split() else ""
            c = self.commands.get(first)
            cat = c.category if c else "Outros"
            groups.setdefault(cat, []).append((keymap.display_key(key), line, c.title if c else line))
        html = ["<style>td{padding:3px 10px 3px 0;} .k{font-family:Consolas,monospace;font-weight:600;}"
                " h3{margin:12px 0 4px 0;}</style>"]
        for cat in sorted(groups):
            html.append(f"<h3>{cat}</h3><table>")
            for k, line, title in groups[cat]:
                html.append(f"<tr><td class='k'>{k}</td><td>{title}</td><td style='color:gray'>{line}</td></tr>")
            html.append("</table>")
        box = QMessageBox(self)
        box.setWindowTitle(f"Atalhos — {len(self.bindings)} no seu keymap")
        box.setText("".join(html))
        edit = box.addButton("Editar atalhos…", QMessageBox.ActionRole)
        box.addButton(QMessageBox.Close)
        box.exec_()
        if box.clickedButton() is edit:
            self.keymap_editor()

    def about(self):
        QMessageBox.about(
            self, "Sobre o ReproDoctor",
            f"<h2 style='font-family:Georgia'>ReproDoctor {__version__}</h2>"
            "<p>Reprodutor de áudio, vídeo e audiolivros.<br>"
            "<i>Poder total a quem usa. Tudo é um comando.</i></p>"
            f"<p>Motor em uso: <b>{self.engine.name}</b><br>"
            f"Comandos: <b>{len(self.commands.all(include_hidden=True))}</b> · "
            f"Atalhos: <b>{len(self.bindings)}</b> · Temas: <b>{len(theme.available())}</b></p>"
            f"<p>Criado por <b>{__author__}</b>.</p>"
            f"<p style='color:gray'>Sua pasta: {user_dir()}</p>")

    def _open_docs(self):
        self.open_docs("index")

    # ═════════════════════════════════════════════════════════════════
    #  Bandeja do sistema
    # ═════════════════════════════════════════════════════════════════
    def _build_tray(self):
        self.tray = None
        if not QSystemTrayIcon.isSystemTrayAvailable():
            return
        self.tray = QSystemTrayIcon(icons.app_icon(), self)
        m = QMenu()
        for text, line in (("Reproduzir / pausar", "play-pause"), ("Próxima", "next"), ("Anterior", "prev")):
            m.addAction(text, lambda l=line: self.run_command(l))
        m.addSeparator()
        for mins in (15, 30, 60):
            m.addAction(f"Timer {mins} min", lambda x=mins: self.run_command(f"sleep {x}"))
        m.addAction("Desligar timer", lambda: self.run_command("sleep-off"))
        m.addSeparator()
        m.addAction("Mostrar / ocultar", self._toggle_visible)
        m.addAction("Sair", self.quit)
        self.tray_menu = m
        self.tray.setContextMenu(m)
        self.tray.activated.connect(lambda r: self._toggle_visible() if r == QSystemTrayIcon.Trigger else None)
        self.tray.setToolTip("ReproDoctor")
        self.tray.setVisible(self.settings["tray"])

    def _toggle_visible(self):
        if self.isVisible() and not self.isMinimized():
            self.hide()
        else:
            self.showNormal()
            self.raise_()
            self.activateWindow()

    def quit(self):
        self._quitting = True
        self.close()
        QApplication.instance().quit()

    # ═════════════════════════════════════════════════════════════════
    #  Persistência e eventos da janela
    # ═════════════════════════════════════════════════════════════════
    def save_position(self):
        p = self.current_path
        if not p or is_url(p) or self.duration <= 0:
            return
        positions = self.settings["positions"]
        positions.pop(p, None)
        if 3000 < self.pos < self.duration - 5000:
            positions[p] = int(self.pos)
        while len(positions) > 2000:
            positions.pop(next(iter(positions)))

    def _forget_position(self):
        if self.current_path:
            self.settings["positions"].pop(self.current_path, None)

    def _autosave(self):
        if self.state == "playing":
            self.save_position()

    def closeEvent(self, e):
        if (not self._quitting and self.settings["close_to_tray"] and self.tray and self.tray.isVisible()):
            e.ignore()
            self.hide()
            self.tray.showMessage("ReproDoctor", "Continuo tocando aqui na bandeja.", QSystemTrayIcon.Information, 2500)
            return
        self.save_position()
        self.settings["playlist"] = list(self.playlist)
        self.settings["current"] = self.current
        if self.isFullScreen():
            self.exit_fullscreen()
        if self._mini_geo is not None:
            self.restoreGeometry(self._mini_geo)
            self._mini_geo = None
        self.settings["geometry"] = bytes(self.saveGeometry()).hex()
        self.settings["splitter"] = bytes(self.splitter.saveState()).hex()
        self.settings.save()
        self.engine.release()
        self.toast.hide()
        if self.tray:
            self.tray.hide()
        super().closeEvent(e)
        QApplication.instance().quit()

    def eventFilter(self, obj, ev):
        t = ev.type()
        if t == QEvent.MouseButtonDblClick and obj is self.engine.widget:
            self.run_command("fullscreen")
            return True
        if t == QEvent.MouseMove and self.isFullScreen():
            if not self.transport.isVisible():
                self.transport.show()
                while QApplication.overrideCursor():
                    QApplication.restoreOverrideCursor()
            self.idle.start()
        return super().eventFilter(obj, ev)

    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            e.acceptProposedAction()

    def dropEvent(self, e):
        self.open_paths([u.toLocalFile() if u.isLocalFile() else u.toString() for u in e.mimeData().urls()])
