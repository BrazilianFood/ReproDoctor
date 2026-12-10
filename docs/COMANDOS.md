# Referência de comandos — ReproDoctor 2.0.0

> Gerado automaticamente por `tools/gen_docs.py` a partir do registro de comandos.
> Use qualquer um deles na paleta (Ctrl+K), no `keymap.conf` ou num plugin.

**87 comandos · 103 atalhos padrão**


## Arquivos

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `open-url [url]` | Abrir URL… | `Ctrl+U` |
| `open-files` | Abrir arquivos… | `Ctrl+O` |
| `open <caminho> [...]` | Abrir caminhos | — |
| `open-folder` | Abrir pasta… | `Ctrl+Shift+O` |
| `enqueue <caminho> [...]` | Adicionar à fila | — |
| `copy-path` | Copiar caminho | — |
| `copy-timestamp` | Copiar tempo atual | `Ctrl+Shift+C` |
| `reveal-in-folder` | Mostrar na pasta | `Ctrl+E` |

## Capítulos

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `chapter-prev` | Capítulo anterior | `Ctrl+Left`, `PgUp` |
| `chapter <n>` | Ir para capítulo | — |
| `chapter-next` | Próximo capítulo | `Ctrl+Right`, `PgDown` |

## Fila

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `shuffle [on|off]` | Aleatório | `Shift+R` |
| `playlist-load [arquivo]` | Carregar playlist… | `Ctrl+L` |
| `playlist-clear` | Limpar fila | `Ctrl+Shift+Del` |
| `playlist-sort [natural|name|path|reverse|random]` | Ordenar fila | — |
| `playlist-remove` | Remover selecionados | `Del` |
| `repeat [off|all|one|cycle]` | Repetir | `R` |
| `playlist-save [arquivo]` | Salvar playlist… | `Ctrl+S` |

## Interface

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `help-keys` | Atalhos de teclado | `F1` |
| `menubar-toggle` | Barra de menus | `F10` |
| `sidebar-toggle` | Barra lateral | `F9` |
| `accent <#rrggbb|reset>` | Cor de destaque | — |
| `keymap-editor` | Editor de atalhos… | `Ctrl+Shift+K` |
| `ui-zoom <±delta|valor>` | Escala da interface | `Ctrl+=`, `Ctrl+-`, `Ctrl+0` |
| `info` | Informações da mídia | `I` |
| `mini-toggle` | Modo mini | `F8` |
| `osd <texto>` | Mostrar mensagem | — |
| `palette` | Paleta de comandos | `Ctrl+K`, `Ctrl+Shift+P` |
| `preferences` | Preferências… | `Ctrl+,` |
| `theme-cycle` | Próximo tema | `Ctrl+Alt+T` |
| `fullscreen-exit` | Sair da tela cheia / mini | `Esc` |
| `on-top-toggle` | Sempre no topo | `Ctrl+Shift+T` |
| `about` | Sobre | — |
| `fullscreen` | Tela cheia | `F`, `F11` |
| `theme <nome>` | Tema | — |

## Marcadores

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `bookmark-add [rótulo]` | Adicionar marcador | `B` |
| `bookmark-prev` | Marcador anterior | `Alt+B` |
| `bookmark-next` | Próximo marcador | `Shift+B` |
| `ab-loop` | Repetição A-B — 1º uso marca A, 2º marca B, 3º desliga. | `Shift+L` |

## Reprodução

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `skip-forward` | Avançar (preferência) | `Right` |
| `prev` | Faixa anterior | `Media Previous`, `P` |
| `goto-time` | Ir para o tempo… | `Ctrl+G` |
| `seek-to <tempo|%>` | Ir para posição — Posição absoluta: 90, 1:30, 1:02:03 ou 50%. | `Ctrl+R`, `Home`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9` |
| `stop` | Parar | `Media Stop`, `S` |
| `pause` | Pausar | — |
| `next` | Próxima faixa | `Media Next`, `N` |
| `play` | Reproduzir | — |
| `play-pause` | Reproduzir / pausar | `Space`, `K`, `Toggle Media Play/Pause`, `Media Play` |
| `seek <±segundos>` | Saltar (relativo) — Salta N segundos para frente (+) ou para trás (-). Aceita mm:ss. | `J`, `L`, `Shift+Left`, `Shift+Right`, `Alt+Left`, `Alt+Right` |
| `play-index <n>` | Tocar item da fila | — |
| `skip-back` | Voltar (preferência) | `Left` |

## Sistema

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `config-open [folder|keymap|qss|settings|themes|plugins]` | Abrir configuração | — |
| `set <chave> <valor-json>` | Alterar preferência — Edita qualquer chave do settings.json. Ex.: set skip_back 15 | — |
| `toggle <chave>` | Alternar preferência | — |
| `bind <tecla> <comando...>` | Criar atalho — Ex.: bind F12 "speed 1; osd Normal". Grava no keymap.conf. | — |
| `theme-export [nome]` | Exportar tema | — |
| `config-reload` | Recarregar configuração — Relê keymap.conf, temas, user.qss e plugins. | `F5` |
| `unbind <tecla>` | Remover atalho | — |
| `quit` | Sair | `Ctrl+Q` |

## Timer

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `sleep-off` | Timer: desligar | `Ctrl+T, 0` |
| `sleep-extend [minutos]` | Timer: estender | `Shift+T` |
| `sleep-end-track` | Timer: fim da faixa | `Ctrl+T, F` |
| `sleep-end-chapter` | Timer: fim do capítulo | `Ctrl+T, C` |
| `sleep-toggle` | Timer: ligar/desligar — Liga com a última duração usada, ou desliga. | `T` |
| `sleep <minutos>` | Timer: minutos | `Ctrl+T, 1`, `Ctrl+T, 3`, `Ctrl+T, 4`, `Ctrl+T, 6`, `Ctrl+T, 9` |
| `sleep-dialog` | Timer: personalizado… | — |
| `sleep-at <hh:mm>` | Timer: às hh:mm — Pausa num horário do relógio (conta mesmo pausado). | — |

## Velocidade

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `speed-cycle <v1> <v2> [...]` | Alternar entre velocidades | `Ctrl+Shift+S` |
| `speed <valor>` | Definir velocidade — De 0,25× a 4×. O padrão de fábrica é 0,5×. | `Alt+1`, `Alt+2`, `Alt+3`, `Alt+4`, `Alt+5`, `Alt+6`, `Ctrl+Alt+N`, `Ctrl+Alt+F` |
| `speed-mul <fator>` | Multiplicar velocidade | `{`, `}` |
| `speed-step [±n]` | Passo de velocidade | `[`, `]` |
| `speed-add <±delta>` | Somar à velocidade | — |
| `speed-reset` | Velocidade padrão | `Backspace` |
| `speed-dialog` | Velocidade personalizada… | — |

## Volume

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `volume <0-200>` | Definir volume | — |
| `mute` | Mudo | `M` |
| `volume-step [±n]` | Passo de volume | `Up`, `Down` |
| `volume-add <±n>` | Somar ao volume | — |

## Vídeo

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `aspect-cycle` | Alternar proporção | `A` |
| `sub-delay <±ms>` | Atraso da legenda | `Z`, `X` |
| `audio-delay <±ms>` | Atraso do áudio | `Ctrl+Z`, `Ctrl+X` |
| `snapshot` | Capturar imagem | `Ctrl+P` |
| `sub-load [arquivo]` | Carregar legenda… | — |
| `equalizer <n|off>` | Equalizador | — |
| `aspect <16:9|4:3|...|reset>` | Proporção da imagem | — |
| `audio-cycle` | Próxima faixa de áudio | `Shift+A` |
| `sub-cycle` | Próxima legenda | `V` |

## Sintaxe

- Vários comandos numa linha: `speed 1; volume 60; osd "pronto"`
- Tempos: `90`, `1:30`, `1:02:03`, `50%`, `+10`, `-5`
- Teclas com acorde: `Ctrl+T, 3` (até 4 teclas)
