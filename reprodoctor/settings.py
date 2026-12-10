"""Preferências persistentes (settings.json).

Cada chave aqui é documentada em docs/PERSONALIZACAO.md. Chaves desconhecidas
são preservadas: plugins podem guardar o que quiserem no mesmo arquivo.
"""

import copy
import json
import os

from .paths import user_path

SETTINGS_VERSION = 2

DEFAULTS = {
    "settings_version": SETTINGS_VERSION,
    # Reprodução ---------------------------------------------------------
    "engine": "auto",                 # auto | vlc | qt
    "default_speed": 1.0,             # 1× desde a 2.1 (era 0,5× na 1.0/2.0)
    "speed_step": 0.05,
    "speed_presets": [0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0],
    "remember_speed_per_file": False,
    "volume": 80,
    "volume_step": 5,
    "muted": False,
    "skip_back": 10,
    "skip_forward": 30,
    "skip_small": 5,
    "resume": True,
    "repeat": "off",                  # off | all | one
    "shuffle": False,
    # Timer de suspensão -------------------------------------------------
    "sleep_presets": [5, 10, 15, 20, 30, 45, 60, 90, 120],
    "sleep_fade": True,
    "sleep_fade_seconds": 30,
    "sleep_last_minutes": 30,
    "sleep_counts_while_paused": False,
    # Aparência ----------------------------------------------------------
    "theme": "Grafite",
    "accent": "",                     # vazio = cor do tema
    "ui_scale": 1.0,
    "font_family": "",
    "display_font": "",
    "show_menubar": True,
    "sidebar_visible": True,
    "osd": True,
    "osd_ms": 1300,
    "always_on_top": False,
    # Aparência avançada (2.1) — tudo também ajustável por comando ----------
    "accent2": "",                    # segunda cor: degradê no botão play e na barra
    "radius": -1,                     # -1 = raio do tema; 0..28 px
    "density": "normal",              # compact | normal | comfortable
    "icon_stroke": 1.8,               # espessura do traço dos ícones
    "backdrop": "cover",              # cover | gradient | image | none
    "backdrop_image": "",             # papel de parede do palco (modo image)
    "backdrop_opacity": 0.55,
    "backdrop_blur": 80,              # 0 = nítido … 100 = desfocado
    "glow": 34,                       # brilho da cor de destaque no palco (0-120)
    "window_opacity": 1.0,
    "seek_style": "segments",         # segments | continuous
    "seek_height": 4,
    "cover_max": 340,
    "title_scale": 1.0,
    # Sistema ------------------------------------------------------------
    "tray": True,
    "close_to_tray": False,
    "single_instance": True,
    "plugins_enabled": True,
    # Estado -------------------------------------------------------------
    "playlist": [],
    "current": -1,
    "positions": {},
    "speeds": {},
    "bookmarks": {},
    "recent": [],
    "geometry": None,
    "splitter": None,
}


class Settings(dict):
    def __init__(self, path=None):
        super().__init__(copy.deepcopy(DEFAULTS))
        self.path = path or user_path("settings.json")
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                self.update(data)
                self._migrate(data)
        except (OSError, ValueError):
            pass

    def _migrate(self, data):
        """Leva arquivos antigos ao formato atual sem perder escolhas do usuário."""
        old = data.get("settings_version", 1)
        if old < 2:
            # 1.0/2.0 vinham de fábrica com 0,5×; quem nunca mudou passa ao novo padrão 1×.
            if data.get("default_speed") == 0.5:
                self["default_speed"] = 1.0
        self["settings_version"] = SETTINGS_VERSION

    def save(self):
        tmp = self.path + ".tmp"
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(dict(self), f, ensure_ascii=False, indent=1)
            os.replace(tmp, self.path)
        except OSError:
            pass
