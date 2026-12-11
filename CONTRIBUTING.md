# Contribuindo

Bem-vindo, pessoa ou agente.

1. **Respeite a regra de ouro**: todo recurso novo vira um comando registrado
   (veja [docs/ARQUITETURA.md](docs/ARQUITETURA.md#como-adicionar-um-recurso)).
2. **Prefira plugin a núcleo** quando o recurso for de nicho.
3. **Nada de cores fixas** na interface: use os tokens do tema (`self.tokens[...]`).
4. **Ícones** novos vão em `icons.py`, na grade 24×24 com traço 1,8.
5. **Documentar é viver**: todo comando novo ganha descrição em `reprodoctor/command_docs.py` (ou `doc=`).
   Depois de mexer em comandos ou atalhos, rode `python tools/gen_docs.py`, que falha se faltar descrição.
   Recurso novo também ganha linha no guia certo em `docs/` e no `CHANGELOG.md`.
   Chave nova em `settings.DEFAULTS` ou tema embutido novo ganha descrição em `reprodoctor/setting_docs.py`.
   O gerador também atualiza o **Dicionário Atômico** (`docs/dicionario/`): faça commit do
   `dicionario.json` e do `base.json` junto com o código, porque eles guardam os ids perenes.
   Renomeou ou substituiu algo? Declare em `RENOMEACOES` ou `SUCESSORES` no topo de `tools/dicionario.py`
   (veja [docs/DICIONARIO-ATOMICO.md](docs/DICIONARIO-ATOMICO.md)).
6. Temas públicos novos entram em `theme.PUBLIC` com `credit` (autor · origem · licença) e na tabela de `docs/TEMAS.md`.
7. Se quiser, assine o `MURAL.md`.

Teste mínimo antes do commit:

```bash
python -c "import ast,glob;[ast.parse(open(f,encoding='utf-8').read()) for f in glob.glob('reprodoctor/**/*.py',recursive=True)]"
python tools/gen_docs.py
python main.py
```
