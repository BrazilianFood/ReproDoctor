"""O ReproDoctor descrito por ele mesmo.

Reúne, a partir do código vivo, tudo o que o programa declara existir: os
comandos do registro, as chaves de `settings.DEFAULTS` e os temas embutidos.
Cada coisa vira um item com nome, resumo, categoria e as seções da Página
Padrão do Protocolo do Dicionário Atômico 0.4 (M-PAG).

Este módulo não sabe nada de ids: quem dá a cada item uma identidade perene e
grava o export é `tools/dicionario.py`. Aqui fica só o que o próprio programa
usa em tempo de execução, como o comando `dictionary`.
"""

import json
import re

from . import theme
from .setting_docs import GROUPS, SETTING_DOCS, STATE_KEYS, THEME_DOCS
from .settings import DEFAULTS

# Ligação interna (I2): {{comando:speed}}, {{config:default_speed}}, {{tema:Grafite}}
LINK = re.compile(r"\{\{(comando|config|tema):([^{}]+)\}\}")

# Seções do M-PAG, na ordem e com os nomes do protocolo (PAG2).
SECOES = [
    ("cabecalho", "Nome, ID e categoria"),
    ("resumo", "Resumo"),
    ("sintaxe", "Sintaxe / assinatura"),
    ("descricao", "Descrição detalhada"),
    ("parametros", "Argumentos, parâmetros e retorno"),
    ("estados", "Estados, eventos e comportamentos relacionados"),
    ("exemplos", "Exemplos de uso"),
    ("detalhes", "Detalhes e observações"),
    ("alvo", "Localização no código"),
    ("ver_tambem", "Ver também"),
    ("historico", "Histórico de versões da entrada"),
]

ONDE = {
    "comando": "reprodoctor/ui/main_window.py, em MainWindow._register_commands; descrição em reprodoctor/command_docs.py",
    "config": "reprodoctor/settings.py, em DEFAULTS; descrição em reprodoctor/setting_docs.py",
    "tema": "reprodoctor/theme.py, em BUILTIN ou PUBLIC; descrição em reprodoctor/setting_docs.py",
}


def alvo(kind, name):
    return f"{kind}#{name}"


def plain(text):
    """Texto para a tela: as ligações viram só o nome."""
    return LINK.sub(lambda m: m.group(2), text or "")


def links(text):
    """Alvos citados por um texto com ligações internas."""
    return [alvo(k, n) for k, n in LINK.findall(text or "")]


def _compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def collect(commands, bindings):
    """Lista de itens, na ordem: comandos, configurações, temas.

    `commands`: Command do registro (só os de source "core" entram; plugins
    não fazem parte do universo). `bindings`: pares (tecla, linha) do keymap
    padrão.
    """
    reverse = {}  # comando → configurações que o citam
    for key, (_, resumo, _) in SETTING_DOCS.items():
        for kind, name in LINK.findall(resumo):
            if kind == "comando":
                reverse.setdefault(name, []).append(key)

    items = []
    for c in sorted((c for c in commands if c.source == "core"), key=lambda c: (c.category, c.id)):
        keys = [(k, l) for k, l in bindings if l == c.id or l.startswith(c.id + " ")]
        secoes = {"sintaxe": c.usage()}
        if c.args:
            secoes["parametros"] = f"Argumentos: {c.args}. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
        if keys:
            secoes["exemplos"] = "\n".join(f"{k}  →  {l}" for k, l in keys)
        if c.hidden:
            secoes["detalhes"] = "Comando oculto: não aparece nos menus, mas funciona na paleta, no keymap.conf e em plugins."
        if c.id in reverse:
            secoes["ver_tambem"] = ", ".join(f"{{{{config:{k}}}}}" for k in reverse[c.id])
        items.append({"kind": "comando", "chave": c.id, "alvo": alvo("comando", c.id), "nome": c.title,
                      "resumo": c.doc, "categoria": f"Comandos · {c.category}", "secoes": secoes})

    for group, keys in GROUPS.items():
        for key in keys:
            nome, resumo, valores = SETTING_DOCS[key]
            default = DEFAULTS[key]
            ex = f"set {key} {_compact(default)}"
            if isinstance(default, bool):
                ex += f"\ntoggle {key}"
            items.append({"kind": "config", "chave": key, "alvo": alvo("config", key), "nome": nome,
                          "resumo": resumo, "categoria": f"Configurações · {group}",
                          "secoes": {"sintaxe": f"set {key} <valor-json>",
                                     "parametros": f"{valores} Padrão: {_compact(default)}.",
                                     "exemplos": ex,
                                     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser "
                                                 "editada em Preferências ou com {{comando:config-open}} settings.",
                                     "ver_tambem": "{{comando:set}}, {{comando:toggle}}"}})

    for fam, group in ((theme.FAMILY_OWN, theme.BUILTIN), (theme.FAMILY_PUBLIC, theme.PUBLIC)):
        for name, t in group.items():
            tom = "escuro" if t.get("dark", True) else "claro"
            det = (f"Crédito: {t['credit']}. Adaptado com licença MIT." if t.get("credit")
                   else "Tema original do ReproDoctor.")
            items.append({"kind": "tema", "chave": name, "alvo": alvo("tema", name), "nome": name,
                          "resumo": THEME_DOCS[name], "categoria": f"Temas · {fam}",
                          "secoes": {"sintaxe": f"theme {name}",
                                     "parametros": f"Tema {tom}. Cor de destaque {t.get('accent', '')}.",
                                     "detalhes": det,
                                     "ver_tambem": "{{config:theme}}, {{comando:theme-cycle}}, {{comando:theme-export}}"}})
    return items


def missing_docs(commands):
    """O que existe no código e ainda não tem descrição. Documentar é viver."""
    out = [f"comando {c.id}" for c in commands if c.source == "core" and not (c.doc or "").strip()]
    grouped = [k for keys in GROUPS.values() for k in keys]
    for k in DEFAULTS:
        if k in STATE_KEYS:
            continue
        if k not in SETTING_DOCS:
            out.append(f"configuração {k}")
        elif k not in grouped:
            out.append(f"configuração {k} (sem grupo em setting_docs.GROUPS)")
    for name in list(theme.BUILTIN) + list(theme.PUBLIC):
        if name not in THEME_DOCS:
            out.append(f"tema {name}")
    return out


def find(items, term):
    """Procura um item pela chave (id do comando, chave, tema) ou pelo nome."""
    t = (term or "").strip().casefold()
    if not t:
        return None
    for test in (lambda i: i["chave"].casefold() == t, lambda i: i["nome"].casefold() == t,
                 lambda i: i["chave"].casefold().startswith(t), lambda i: t in i["nome"].casefold()):
        hit = next((i for i in items if test(i)), None)
        if hit:
            return hit
    return None
