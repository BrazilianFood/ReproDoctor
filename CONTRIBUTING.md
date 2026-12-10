# Contribuindo

Bem-vindo, pessoa ou agente.

1. **Respeite a regra de ouro**: todo recurso novo vira um comando registrado
   (veja [docs/ARQUITETURA.md](docs/ARQUITETURA.md#como-adicionar-um-recurso)).
2. **Prefira plugin a núcleo** quando o recurso for de nicho.
3. **Nada de cores fixas** na interface: use os tokens do tema (`self.tokens[...]`).
4. **Ícones** novos vão em `icons.py`, na grade 24×24 com traço 1,8.
5. Depois de mexer em comandos ou atalhos: `python tools/gen_docs.py`.
6. Registre a mudança no `CHANGELOG.md` e, se quiser, assine o `MURAL.md`.

Teste mínimo antes do commit:

```bash
python -c "import ast,glob;[ast.parse(open(f,encoding='utf-8').read()) for f in glob.glob('reprodoctor/**/*.py',recursive=True)]"
python tools/gen_docs.py
python main.py
```
