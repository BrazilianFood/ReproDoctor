# Arquitetura

## Um princípio, uma consequência

> **Se existe um botão, existe um comando. Se existe um comando, ele pode ir para qualquer tecla.**

```text
  keymap.conf ─┐     paleta Ctrl+K ─┐     menus/botões ─┐     bandeja ─┐     plugins ─┐
               ▼                    ▼                   ▼              ▼              ▼
        ┌──────────────────────────────────────────────────────────────────────────────┐
        │  CommandRegistry.run("speed 1.25; osd 'ok'")      commands.py                │
        │     split_commands → tokenize (shlex, sem escape de '\') → Command.fn(args)  │
        └──────────────────────────────────────────────────────────────────────────────┘
                                              │
                                              ▼
                       MainWindow (estado, fila, capítulos, timer, OSD)
                                              │
                                              ▼
                         BaseEngine ◄── VlcEngine (libVLC) | QtEngine (WMF)
```

## Módulos

| Módulo | Responsabilidade | Destaque |
|---|---|---|
| `commands.py` | Registro, parser de linhas, `parse_time` | `;` respeita aspas e caminhos do Windows sobrevivem (`escape=""`) |
| `keymap.py` | `keymap.conf` ⇄ lista de pares | Separador de 2+ espaços permite teclas com espaço (`Media Next`) |
| `theme.py` | Tokens → QPalette + QSS | 6 temas da casa + 11 públicos; herança (`extends`); importadores base16/VS Code/Windows Terminal |
| `command_docs.py` | Descrição de cada comando | O registro completa o `doc`; `gen_docs.py` falha se faltar algum |
| `setting_docs.py` | Descrição de cada configuração e tema embutido | Ligações `{{comando:x}}` entre entradas |
| `dicionario.py` | O programa descrito por ele mesmo | Reúne comandos, configurações e temas para o Dicionário Atômico e para o comando `dictionary` |
| `icons.py` | 40 ícones em `QPainterPath` | Grade 24×24, traço 1,8; retintados em `set_colors` |
| `plugins.py` | Carregamento isolado e API | Falhas não propagam: vão para o log |
| `engines.py` | Interface única para dois motores | O VLC é consultado a cada 200 ms (sem callbacks entre threads) |
| `mp4meta.py` | Capítulos, capa e tags MP4 | Lê só o átomo `moov`; nunca o arquivo inteiro |
| `ui/widgets.py` | SeekBar, Stage, PlayButton, Pill, Toast | Tudo pintado à mão |
| `ui/main_window.py` | Estado e comandos | `_register_commands` é o índice do programa |
| `app.py` | Bootstrap, instância única, `--selftest` | `QLocalServer` recebe arquivos de novas instâncias |
| `tools/` | Ícone, documentação, dicionário, executável, instalador | O ícone vem de `icons.brand_mark`, o mesmo desenho da janela; `dicionario.py` guarda os ids perenes |

## Decisões que valem registro

- **Motor duplo.** O libVLC dá cobertura total de formatos. O Media Foundation garante que o
  programa funcione sem nada instalado. O backend DirectShow do Qt foi descartado porque não decodifica
  AAC/H.264 (testado), e por isso `QT_MULTIMEDIA_PREFERRED_PLUGINS=windowsmediafoundation`.
- **OSD como janela `Qt.ToolTip`.** Vídeo nativo (HWND) cobre qualquer widget irmão; uma janela
  de topo, não.
- **Timer em segundos reais.** Nos modos de faixa e capítulo, o restante é `(fim - pos) / velocidade`.
- **Menus mostram teclas sem registrá-las.** O texto após `\t` exibe o atalho; quem dispara é o
  `QShortcut` do keymap. Assim, mudar o keymap atualiza os menus sem duplicar disparos.
- **Aparência em camadas.** Tema → ajustes (`settings.json`, valem para qualquer tema) → `user.qss` →
  plugins. `theme.resolve` funde as duas primeiras; o QSS é gerado com densidade e raio já aplicados.
- **Migração de preferências.** `settings_version` permite mudar padrões sem atropelar escolhas: na 2.1,
  quem tinha 0,5× de fábrica passou a 1×, e quem escolheu outro valor o manteve.
- **Documentação gerada.** `tools/gen_docs.py` instancia a janela fora da tela e extrai comandos,
  atalhos e temas para `COMANDOS.md` e `data.js`.
- **Dicionário Atômico.** Na 2.2 o ReproDoctor adotou o Protocolo do Dicionário Atômico 0.4
  ([DICIONARIO-ATOMICO.md](DICIONARIO-ATOMICO.md)). O id de cada entrada é opaco e o nome do comando
  fica no `alvo`, porque os nomes de comando são interface pública do `keymap.conf` e um id com
  significado deixaria de ser verdadeiro ao renomear. O livro de registro das identidades é o próprio
  export versionado (`docs/dicionario/dicionario.json`); não há banco de dados à parte.

## Como adicionar um recurso

1. Escreva o método na `MainWindow` (ou num plugin).
2. Registre um comando em `_register_commands` com título, categoria e argumentos, e descreva-o em
   `command_docs.py` (ou passe `doc=`). Sem descrição, `gen_docs.py` recusa a referência: documentar é viver.
3. (Opcional) Dê a ele uma tecla em `DEFAULT_KEYMAP` e um item em `build_menus`.
4. Rode `python tools/gen_docs.py` e faça commit de `docs/dicionario/` junto.

Pronto: o recurso aparece na paleta, no editor de atalhos, no F1, nos menus, na documentação e no
Dicionário Atômico, com id próprio e registro de criação. Uma chave nova de configuração segue o mesmo
caminho, com a descrição em `setting_docs.py`.
