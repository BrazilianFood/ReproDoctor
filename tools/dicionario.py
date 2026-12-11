"""Export do Dicionário Atômico do ReproDoctor.

Implementa o Protocolo do Dicionário Atômico 0.4 (perfil Vivo + M-SUC):
https://github.com/BrazilianFood/BrazilianFood/tree/main/protocolo-do-dicionario

É chamado por `tools/gen_docs.py`; não precisa ser rodado sozinho. Recebe os
itens de `reprodoctor.dicionario.collect` e:

1. dá a cada item um id opaco e perene, reaproveitando o do export anterior
   (docs/dicionario/dicionario.json, que é o livro de registro das identidades);
2. marca como removida (nunca apaga) toda entrada cujo alvo saiu do código;
3. registra no histórico (M-HIS) cada criação, alteração, remoção e reativação;
4. converte as ligações internas {{tipo:nome}} em [[id|nome]] (I2);
5. confere o Núcleo (V1 a V7) e os módulos, e recusa gravar se algo falhar;
6. grava o export, o dicionário legível (docs/DICIONARIO.md) e, se tudo
   passar, a linha de base (docs/dicionario/base.json).

Renomear um comando, uma chave ou um tema sem perder a identidade: declare em
RENOMEACOES o alvo antigo e o novo. Trocar uma coisa por outra(s): declare em
SUCESSORES. Veja docs/DICIONARIO-ATOMICO.md.
"""

import copy
import datetime
import json
import os
import secrets
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "docs", "dicionario")
EXPORT = os.path.join(DIR, "dicionario.json")
BASE = os.path.join(DIR, "base.json")
LEGIVEL = os.path.join(ROOT, "docs", "DICIONARIO.md")

PROTOCOLO = "dicionario-atomico/0.4"
MODULOS = ["M-PAG/0.4", "M-CAT/0.4", "M-IDX/0.4", "M-HIS/0.4", "M-COD/0.4", "M-SUC/0.4"]
PERFIL = "Vivo + M-SUC"

# A mesma coisa mudou de nome ou de lugar: o id fica (A2, I4). alvo antigo → alvo novo.
RENOMEACOES = {}
# Uma coisa removida foi substituída por outra(s) (M-SUC). alvo removido → [alvos sucessores].
SUCESSORES = {}

RESERVADOS = set("[]|:\\")
ALFABETO = "abcdefghijklmnopqrstuvwxyz234567"  # base32 minúsculo: 10 caracteres = 50 bits
CAMPOS = ("nome", "resumo", "alvo", "categoria", "secoes", "removida", "sucessores")


class Falha(Exception):
    pass


def _novo_id(usados):
    while True:
        i = "".join(secrets.choice(ALFABETO) for _ in range(10))
        if i not in usados:
            usados.add(i)
            return i


def _ler(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _gravar(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


def _converter(texto, ids):
    """{{tipo:nome}} → [[id|nome]]. Ligação que não resolve é falha (A3/V4)."""
    from reprodoctor.dicionario import LINK

    def troca(m):
        alvo = f"{m.group(1)}#{m.group(2)}"
        if alvo not in ids:
            raise Falha(f"ligação para '{alvo}', que não está no dicionário")
        return f"[[{ids[alvo]}|{m.group(2)}]]"
    if "[[" in LINK.sub("", texto):
        texto = texto.replace("[[", "\\[[")  # [[ literal vira escape (S2)
    return LINK.sub(troca, texto)


def montar(itens, anterior, versao, hoje):
    """Monta o novo export a partir dos itens e do export anterior."""
    antigas = {e["alvo"]: e for e in (anterior or {}).get("entradas", [])}
    usados = {e["id"] for e in antigas.values()}
    for velho, novo in RENOMEACOES.items():
        if velho in antigas and novo not in antigas:
            antigas[novo] = antigas.pop(velho)

    ids = {}
    for it in itens:
        ids[it["alvo"]] = antigas[it["alvo"]]["id"] if it["alvo"] in antigas else _novo_id(usados)
    for alvo, e in antigas.items():
        ids.setdefault(alvo, e["id"])

    def registro(tipo, descricao):
        return {"data": hoje, "versao": versao, "tipo": tipo, "descricao": descricao}

    entradas, vivos = [], set()
    for it in itens:
        vivos.add(it["alvo"])
        e = {"id": ids[it["alvo"]], "nome": it["nome"], "resumo": _converter(it["resumo"], ids),
             "alvo": it["alvo"], "categoria": it["categoria"],
             "secoes": {k: (v if k in ("sintaxe", "exemplos") else _converter(v, ids))
                        for k, v in it["secoes"].items()}}
        velha = antigas.get(it["alvo"])
        hist = list(velha.get("historico", [])) if velha else []
        if velha is None:
            hist.append(registro("criacao", "Entrada criada." if anterior else
                                 "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."))
        elif velha.get("removida"):
            hist.append(registro("reativacao", f"{it['nome']} voltou a existir no código."))
        else:
            mudou = [c for c in CAMPOS if velha.get(c) != e.get(c)]
            if mudou:
                txt = "Mudou: " + ", ".join(mudou) + "."
                if "alvo" in mudou:
                    txt += f" Alvo anterior: {velha['alvo']} (mesma coisa, declarada em RENOMEACOES)."
                hist.append(registro("alteracao", txt))
        e["historico"] = hist
        entradas.append(e)

    for alvo, velha in antigas.items():
        if alvo in vivos:
            continue
        e = copy.deepcopy(velha)
        if not e.get("removida"):
            e["removida"] = True
            e["historico"] = e.get("historico", []) + [registro("remocao", f"{alvo} saiu do código.")]
        if alvo in SUCESSORES:
            novos = [ids[a] for a in SUCESSORES[alvo] if a in ids]
            if novos and e.get("sucessores") != novos:
                e["sucessores"] = novos
                e["historico"].append(registro("alteracao", "Mudou: sucessores."))
        entradas.append(e)

    taxonomia = {}
    for e in entradas:
        raiz = e["categoria"].split(" · ")[0]
        taxonomia.setdefault(raiz, {})
        taxonomia.setdefault(e["categoria"], {"pai": raiz})
    return {
        "protocolo": PROTOCOLO,
        "conformidade": {"perfil": PERFIL, "modulos": MODULOS},
        "universo": {
            "descricao": "Tudo o que o ReproDoctor declara existir: os comandos do núcleo, as chaves de "
                         "configuração do settings.json e os temas embutidos. Comandos de plugins e temas "
                         "do usuário ficam fora.",
            "fonte": "gerado",
            "gerador": "tools/gen_docs.py: registro de comandos (source core), settings.DEFAULTS menos as chaves "
                       "de estado, theme.BUILTIN e theme.PUBLIC",
            "normalizacao": ["nfc"],
            "inventario": [it["alvo"] for it in itens],
        },
        "taxonomia": taxonomia,
        "entradas": entradas,
    }


# ─── verificação própria (o verificador de referência é opcional) ─────────
def verificar(doc, base):
    """Confere V1 a V7 e as regras de M-CAT, M-HIS e M-SUC. Devolve (falhas, cobertura)."""
    import re
    falhas = []
    ligacao = re.compile(r"(?<!\\)\[\[([^\[\]|\n]+)(?:\|[^\n]*?)?\]\]")
    ent = doc["entradas"]
    ids = [e["id"] for e in ent]
    porid = {e["id"]: e for e in ent}
    for e in ent:  # V1
        for c in ("id", "nome", "resumo", "alvo"):
            if not isinstance(e.get(c), str) or not e[c].strip():
                falhas.append(f"V1: entrada {e.get('id')} sem {c}")
    if len(set(ids)) != len(ids):  # V2
        falhas.append("V2: id repetido")
    for i in ids:
        if any(ch in RESERVADOS or ch.isspace() for ch in i):
            falhas.append(f"V2: id {i} com caractere reservado")
    if base:  # V3
        for e in base.get("entradas", []):
            if e["id"] not in porid:
                falhas.append(f"V3: o id {e['id']} ({e['alvo']}) sumiu")
    for e in ent:  # V4 (resumo, secoes portadoras, historico, sucessores)
        textos = [e["resumo"]] + [v for k, v in e.get("secoes", {}).items() if k not in ("sintaxe", "exemplos")]
        textos += [h["descricao"] for h in e.get("historico", [])]
        for t in textos:
            for alvo_id in ligacao.findall(t):
                if alvo_id not in porid:
                    falhas.append(f"V4: {e['id']} liga para {alvo_id}, que não existe")
        for s in e.get("sucessores", []):  # SUC2/SUC3
            if s not in porid or s == e["id"]:
                falhas.append(f"SUC: sucessor inválido em {e['id']}")
        if e.get("sucessores") and not e.get("removida"):
            falhas.append(f"SUC1: {e['id']} ativa com sucessores")
    nfc = lambda s: unicodedata.normalize("NFC", s)
    inv = {nfc(a) for a in doc["universo"]["inventario"]}
    ativos = {nfc(e["alvo"]) for e in ent if not e.get("removida")}
    for a in sorted(inv - ativos):  # V5
        falhas.append(f"V5: '{a}' sem entrada ativa")
    for a in sorted(ativos - inv):  # V6
        falhas.append(f"V6: entrada ativa com alvo '{a}' fora do inventário")
    tax = doc["taxonomia"]
    for e in ent:  # CAT2, HIS1/HIS2
        if not e.get("removida") and e.get("categoria") not in tax:
            falhas.append(f"CAT2: {e['id']} com categoria fora da taxonomia")
        for h in e.get("historico", []):
            if h.get("tipo") not in ("criacao", "alteracao", "remocao", "reativacao"):
                falhas.append(f"HIS2: tipo inválido em {e['id']}")
    for e in ent:  # SUC4: sem ciclos
        vistos, fila = set(), list(e.get("sucessores", []))
        while fila:
            s = fila.pop()
            if s == e["id"]:
                falhas.append(f"SUC4: ciclo a partir de {e['id']}")
                break
            if s not in vistos:
                vistos.add(s)
                fila += porid.get(s, {}).get("sucessores", [])
    cobertura = len(inv & ativos) / len(inv) if inv else 1.0
    return falhas, cobertura


# ─── dicionário legível (M-PAG, M-IDX) ────────────────────────────────────
def _md(texto):
    import re
    texto = re.sub(r"(?<!\\)\[\[([^\[\]|\n]+)\|([^\n]*?)\]\]", r"[\2](#\1)", texto)
    texto = re.sub(r"(?<!\\)\[\[([^\[\]|\n]+)\]\]", r"[\1](#\1)", texto)
    return texto.replace("\\[[", "[[")


def legivel(doc, cobertura, versao):
    from reprodoctor.dicionario import ONDE, SECOES
    ent = doc["entradas"]
    ativas = sorted((e for e in ent if not e.get("removida")), key=lambda e: e["nome"].casefold())
    removidas = [e for e in ent if e.get("removida")]
    repetidos = {n for n in (e["nome"].casefold() for e in ativas)
                 if sum(1 for x in ativas if x["nome"].casefold() == n) > 1}
    tipo = {"comando": "comando", "config": "configuração", "tema": "tema"}

    def rotulo_de(e):  # desfaz homônimos: "Volume" comando × "Volume" configuração
        if e["nome"].casefold() in repetidos:
            return f"{e['nome']} ({tipo.get(e['alvo'].split('#', 1)[0], '')})"
        return e["nome"]
    L = [f"# Dicionário do ReproDoctor {versao}", "",
         "> Gerado automaticamente por `tools/gen_docs.py`. Não edite à mão: edite as descrições em "
         "`reprodoctor/command_docs.py` e `reprodoctor/setting_docs.py`.", "",
         f"**Conforme ao Protocolo do Dicionário Atômico 0.4, perfil {PERFIL}.** "
         f"{len(ativas)} entradas ativas, {len(removidas)} removidas, cobertura do inventário de "
         f"{round(cobertura * 100)}%. O export de referência está em "
         "[`dicionario/dicionario.json`](dicionario/dicionario.json) e a explicação da adoção em "
         "[DICIONARIO-ATOMICO.md](DICIONARIO-ATOMICO.md).", "",
         "## Índice alfabético", ""]
    letra = None
    linha = []
    for e in ativas:
        inicial = unicodedata.normalize("NFD", e["nome"][0])[0].upper()
        if inicial != letra:
            if linha:
                L.append(" · ".join(linha))
                L.append("")
            letra, linha = inicial, []
            L.append(f"**{letra}**  ")
        linha.append(f"[{rotulo_de(e)}](#{e['id']})")
    if linha:
        L += [" · ".join(linha), ""]
    L += ["## Índice por categoria", ""]
    raizes = [c for c, v in doc["taxonomia"].items() if "pai" not in v]
    for raiz in raizes:
        L.append(f"- **{raiz}**")
        for cat, v in doc["taxonomia"].items():
            if v.get("pai") == raiz:
                membros = [e for e in ativas if e["categoria"] == cat]
                if membros:
                    L.append(f"  - {cat.split(' · ', 1)[1]}: " +
                             ", ".join(f"[{rotulo_de(e)}](#{e['id']})" for e in membros))
    L += ["", "## Entradas", ""]
    for e in sorted(ativas, key=lambda e: (e["categoria"], e["nome"].casefold())) + removidas:
        s = e.get("secoes", {})
        kind = e["alvo"].split("#", 1)[0]
        titulo = (rotulo_de(e) if not e.get("removida") else e["nome"]) + (" *(removida)*" if e.get("removida") else "")
        L += [f'### <a id="{e["id"]}"></a>{titulo}', ""]
        for chave, rotulo in SECOES:
            if chave == "cabecalho":
                L.append(f"- **{rotulo}:** {e['nome']} · `{e['id']}` · {e.get('categoria', '')}")
            elif chave == "resumo":
                L.append(f"- **{rotulo}:** {_md(e['resumo'])}")
                if e.get("sucessores"):
                    nomes = {x["id"]: x["nome"] for x in ent}
                    L.append("  - Substituída por: " + ", ".join(f"[{nomes[i]}](#{i})" for i in e["sucessores"]))
            elif chave == "alvo":
                L.append(f"- **{rotulo}:** `{e['alvo']}` — {ONDE.get(kind, '')}")
            elif chave == "historico":
                if e.get("historico"):
                    L.append(f"- **{rotulo}:** " + "; ".join(
                        f"{h['data']} · {h['versao']} · {h['tipo']}: {_md(h['descricao'])}" for h in e["historico"]))
            elif chave in s:
                valor = s[chave]
                if chave in ("sintaxe", "exemplos"):
                    L += [f"- **{rotulo}:**", "", "  ```", *("  " + x for x in valor.split("\n")), "  ```"]
                else:
                    L.append(f"- **{rotulo}:** {_md(valor)}")
        L.append("")
    return "\n".join(L)


def oficial(caminho):
    """Roda o verificador de referência do protocolo, se indicado. Devolve o código de saída."""
    # -X utf8: os verificadores 0.3 e 0.4 quebram em saída cp1252 (corrigido na 0.4.1; issue #22)
    args = [sys.executable, "-X", "utf8", caminho, EXPORT]
    args += ["--base", BASE] if os.path.exists(BASE) else ["--primeira"]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout.strip())
    return r.returncode


def gerar(itens, versao, verificador=None):
    """Monta, confere e grava. Levanta Falha se o dicionário não for conforme."""
    anterior = _ler(EXPORT)
    base = _ler(BASE)
    hoje = datetime.date.today().isoformat()
    doc = montar(itens, anterior, versao, hoje)
    if anterior and json.dumps(_sem_hist(anterior), sort_keys=True) == json.dumps(_sem_hist(doc), sort_keys=True):
        doc = anterior  # nada mudou: o export fica idêntico, byte a byte
    falhas, cobertura = verificar(doc, base)
    if falhas:
        raise Falha("Dicionário não conforme:\n  " + "\n  ".join(falhas[:40]))
    _gravar(EXPORT, doc)
    with open(LEGIVEL, "w", encoding="utf-8", newline="\n") as f:
        f.write(legivel(doc, cobertura, versao))
    if verificador:
        codigo = oficial(verificador)
        if codigo != 0:
            raise Falha(f"o verificador de referência devolveu {codigo}")
    _gravar(BASE, doc)  # linha de base: último export em que tudo passou
    return doc, cobertura


def _sem_hist(doc):
    d = copy.deepcopy(doc)
    for e in d.get("entradas", []):
        e.pop("historico", None)
    return d
