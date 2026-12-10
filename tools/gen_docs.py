"""Gera docs/COMANDOS.md e docs/data.js a partir do código vivo.

A documentação de comandos nunca mente: ela é extraída do registro real.

    python tools/gen_docs.py
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ["REPRODOCTOR_HOME"] = tempfile.mkdtemp(prefix="rd-docs-")
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtWidgets import QApplication  # noqa: E402

from reprodoctor import __author__, __version__, keymap, theme  # noqa: E402


def main():
    app = QApplication(sys.argv)  # noqa: F841
    from reprodoctor.settings import DEFAULTS, Settings
    from reprodoctor.ui.main_window import MainWindow
    from reprodoctor.engines import QtEngine

    st = Settings()
    st["plugins_enabled"] = False
    w = MainWindow(settings=st, engine=QtEngine())
    cmds = w.commands.all(include_hidden=True)
    binds = keymap.default_entries()
    # Documentar é viver: nenhum comando nasce sem descrição.
    missing = [c.id for c in cmds if not c.doc]
    if missing:
        raise SystemExit("Comandos sem documentação (veja reprodoctor/command_docs.py): " + ", ".join(missing))

    lines = [f"# Referência de comandos — ReproDoctor {__version__}", "",
             "> Gerado automaticamente por `tools/gen_docs.py` a partir do registro de comandos.",
             "> Use qualquer um deles na paleta (Ctrl+K), no `keymap.conf` ou num plugin.", "",
             f"**{len(cmds)} comandos · {len(binds)} atalhos padrão**", ""]
    cat = None
    for c in cmds:
        if c.category != cat:
            cat = c.category
            lines += ["", f"## {cat}", "", "| Comando | O que faz | Teclas padrão |", "|---|---|---|"]
        keys = [k for k, l in binds if l == c.id or l.startswith(c.id + " ")]
        doc = f"**{c.title}** — {c.doc}"
        lines.append(f"| `{c.usage()}` | {doc} | {', '.join(f'`{k}`' for k in keys) or '—'} |")
    lines += ["", "## Sintaxe", "",
              "- Vários comandos numa linha: `speed 1; volume 60; osd \"pronto\"`",
              "- Tempos: `90`, `1:30`, `1:02:03`, `50%`, `+10`, `-5`",
              "- Teclas com acorde: `Ctrl+T, 3` (até 4 teclas)", ""]
    with open(os.path.join(ROOT, "docs", "COMANDOS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    data = {
        "version": __version__, "author": __author__,
        "commands": [{"id": c.id, "title": c.title, "category": c.category, "args": c.args, "doc": c.doc}
                     for c in cmds],
        "keymap": [{"key": k, "line": l} for k, l in binds],
        "themes": {n: {k: t[k] for k in ("bg", "surface", "surface2", "elevated", "border", "text",
                                          "muted", "accent", "on_accent", "dark")}
                   for n, t in theme.available().items() if n in theme.BUILTIN or n in theme.PUBLIC},
        "families": {n: t.get("family") for n, t in theme.available().items()},
        "credits": {n: t.get("credit", "") for n, t in theme.available().items() if t.get("credit")},
        "settings": {k: v for k, v in DEFAULTS.items()
                     if k not in ("playlist", "positions", "speeds", "bookmarks", "recent", "geometry",
                                  "splitter", "current")},
    }
    with open(os.path.join(ROOT, "docs", "data.js"), "w", encoding="utf-8") as f:
        f.write("// Gerado por tools/gen_docs.py — não edite à mão.\nwindow.RD = ")
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write(";\n")
    # a página interativa carrega os mesmos dados embutidos (funciona até em file:// e data:)
    page = os.path.join(ROOT, "docs", "index.html")
    if os.path.exists(page):
        with open(page, "r", encoding="utf-8") as f:
            html = f.read()
        start, end = "/*RD-DATA:BEGIN*/", "/*RD-DATA:END*/"
        i, j = html.find(start), html.find(end)
        if i >= 0 and j > i:
            blob = "window.RD=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";"
            html = html[:i + len(start)] + blob + html[j:]
            with open(page, "w", encoding="utf-8", newline="\n") as f:
                f.write(html)
    w.engine.release()
    print(f"{len(cmds)} comandos, {len(binds)} atalhos → docs/COMANDOS.md, docs/data.js")


if __name__ == "__main__":
    main()
