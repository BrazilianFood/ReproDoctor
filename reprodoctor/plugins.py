"""Plugins: arquivos .py em ``%APPDATA%\\ReproDoctor\\plugins``.

Cada plugin define ``setup(api)``. Exemplo mínimo::

    def setup(api):
        @api.command("ola", "Dizer olá", args="[nome]")
        def ola(args):
            api.osd(f"Olá, {args[0] if args else 'mundo'}!")

        api.on("track-changed", lambda path: api.log(f"Tocando {path}"))

Eventos: track-changed(path) · state-changed(state) · speed-changed(v)
         sleep-fired() · end-reached(path) · command(line)
"""

import importlib.util
import os
import sys
import traceback

from .paths import user_path

README = """Plugins do ReproDoctor
=====================

Coloque aqui arquivos .py com uma função setup(api). Eles são carregados ao
abrir o programa e em F5 (config-reload). Um arquivo que começa com "_" é ignorado.

API resumida (detalhes em docs/PERSONALIZACAO.md):
  api.command(id, titulo, categoria="Plugins", args="", doc="")  -> decorador
  api.run("speed 1.5; osd 'oi'")   executa linhas de comando
  api.on(evento, funcao)           eventos: track-changed, state-changed,
                                   speed-changed, sleep-fired, end-reached, command
  api.osd(texto)                   mensagem flutuante
  api.settings                     dicionário de preferências (persistido)
  api.window / api.engine          acesso total (poder absoluto, use com carinho)
  api.log(texto)                   escreve em plugins.log
"""


class PluginAPI:
    def __init__(self, window, name):
        self.window = window
        self.name = name

    @property
    def engine(self):
        return self.window.engine

    @property
    def settings(self):
        return self.window.settings

    def command(self, id, title, category="Plugins", args="", doc=""):
        def deco(fn):
            self.window.commands.add(id, title, category, fn, args, doc, source=self.name)
            return fn
        return deco

    def run(self, line):
        self.window.run_command(line)

    def on(self, event, fn):
        self.window.events.setdefault(event, []).append(fn)

    def osd(self, text, icon="info"):
        self.window.osd(text, icon)

    def log(self, text):
        try:
            with open(user_path("plugins.log"), "a", encoding="utf-8") as f:
                f.write(f"[{self.name}] {text}\n")
        except OSError:
            pass


def plugins_dir():
    d = user_path("plugins", mkdir=True)
    readme = os.path.join(d, "LEIA-ME.txt")
    if not os.path.exists(readme):
        with open(readme, "w", encoding="utf-8") as f:
            f.write(README)
    return d


def load_all(window):
    """Carrega todos os plugins; devolve lista de (nome, ok, mensagem)."""
    report = []
    d = plugins_dir()
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".py") or fn.startswith("_"):
            continue
        name = fn[:-3]
        try:
            spec = importlib.util.spec_from_file_location(f"reprodoctor_plugin_{name}", os.path.join(d, fn))
            mod = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = mod
            spec.loader.exec_module(mod)
            if hasattr(mod, "setup"):
                mod.setup(PluginAPI(window, name))
            report.append((name, True, "ok"))
        except Exception:
            msg = traceback.format_exc(limit=3)
            report.append((name, False, msg))
            PluginAPI(window, name).log(msg)
    return report
