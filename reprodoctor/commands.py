"""O coração do ReproDoctor: tudo é um comando.

Menus, atalhos, paleta de comandos, ícone da bandeja e plugins não chamam
funções diretamente: eles executam *linhas de comando* como

    seek -10
    speed 1.25; osd "Mais rápido"
    sleep 30

Isso torna qualquer ação combinável, atribuível a qualquer tecla e
programável por quem usa — sem tocar no código.
"""

import shlex


class CommandError(Exception):
    pass


class Command:
    __slots__ = ("id", "title", "category", "fn", "args", "doc", "source", "hidden")

    def __init__(self, id, title, category, fn, args="", doc="", source="core", hidden=False):
        self.id = id
        self.title = title
        self.category = category
        self.fn = fn
        self.args = args
        self.doc = doc
        self.source = source
        self.hidden = hidden

    def usage(self):
        return f"{self.id} {self.args}".strip()


def split_commands(line):
    """Divide 'a 1; b "x;y"; c' em ['a 1', 'b "x;y"', 'c'] respeitando aspas."""
    out, buf, quote = [], [], None
    for ch in line:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == ";":
            out.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    out.append("".join(buf).strip())
    return [c for c in out if c]


def tokenize(part):
    lex = shlex.shlex(part, posix=True)
    lex.whitespace_split = True
    lex.escape = ""          # caminhos do Windows usam '\'
    lex.commenters = ""
    return list(lex)


class CommandRegistry:
    def __init__(self):
        self._cmds = {}
        self.listeners = []     # callbacks(line) chamados após cada execução

    def add(self, id, title, category, fn, args="", doc="", source="core", hidden=False):
        if not doc:
            from .command_docs import DOCS  # documentar é viver
            doc = DOCS.get(id, "")
        self._cmds[id] = Command(id, title, category, fn, args, doc, source, hidden)
        return self._cmds[id]

    def remove(self, id):
        self._cmds.pop(id, None)

    def get(self, id):
        return self._cmds.get(id)

    def __contains__(self, id):
        return id in self._cmds

    def all(self, include_hidden=False):
        cmds = [c for c in self._cmds.values() if include_hidden or not c.hidden]
        return sorted(cmds, key=lambda c: (c.category, c.title))

    def run(self, line):
        """Executa uma linha (pode conter vários comandos separados por ';')."""
        for part in split_commands(line or ""):
            tokens = tokenize(part)
            if not tokens:
                continue
            cmd = self._cmds.get(tokens[0])
            if cmd is None:
                raise CommandError(f"Comando desconhecido: {tokens[0]}")
            try:
                cmd.fn(tokens[1:])
            except CommandError:
                raise
            except (ValueError, IndexError) as e:
                raise CommandError(f"{cmd.usage()} — argumento inválido ({e})") from e
        for cb in list(self.listeners):
            cb(line)


# Utilidades para quem implementa comandos ---------------------------------

def arg(args, i, default=None, cast=str):
    if i < len(args):
        return cast(args[i])
    if default is None:
        raise CommandError("argumento obrigatório ausente")
    return default


def parse_time(text, duration=0):
    """'90', '1:30', '01:02:03', '50%', '+10', '-5' -> (ms, relativo?)."""
    t = text.strip().replace(",", ".")
    rel = t[:1] in "+-"
    if t.endswith("%"):
        return int(float(t[:-1]) / 100 * duration), False
    sign = -1 if t.startswith("-") else 1
    t = t.lstrip("+-")
    secs = 0.0
    for p in t.split(":"):
        secs = secs * 60 + float(p)
    return int(sign * secs * 1000), rel
