# Referência de comandos — ReproDoctor 2.2.0

> Gerado automaticamente por `tools/gen_docs.py` a partir do registro de comandos.
> Use qualquer um deles na paleta (Ctrl+K), no `keymap.conf` ou num plugin.

**103 comandos · 104 atalhos padrão**


## Aparência

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `radius <0-28|reset>` | **Arredondamento** — Arredondamento dos cantos em px, para qualquer tema; reset volta ao do tema. | — |
| `glow <0-120>` | **Brilho da cor no palco** — Intensidade do brilho da cor de destaque no palco (0 desliga). | — |
| `density <compact|normal|comfortable>` | **Densidade** — Espaçamento das listas e botões: compact, normal ou comfortable. | — |
| `backdrop-blur <0-100>` | **Desfoque do fundo** — Quanto desfocar a capa ou o papel de parede no fundo do palco (0 = nítido). | — |
| `title-scale <0.6-2>` | **Escala dos títulos** — Tamanho dos títulos em serifa, relativo ao padrão. | — |
| `backdrop <cover|gradient|image|none>` | **Fundo do palco** — cover = capa desfocada; gradient = brilho da cor; image = papel de parede; none = liso. | — |
| `theme-import [arquivo]` | **Importar tema público** — Converte temas do VS Code (.json), base16/base24 (.yaml) e Windows Terminal (.json) em temas ReproDoctor. | — |
| `backdrop-opacity <0-1>` | **Opacidade do fundo** — Opacidade da imagem de fundo do palco (0 = invisível, 1 = plena). | — |
| `wallpaper [imagem|none]` | **Papel de parede** — Define a imagem de fundo do palco e liga o modo image. | — |
| `appearance-reset` | **Restaurar aparência** — Volta todas as chaves de aparência avançada ao padrão de fábrica (mantém o tema). | — |
| `accent2 [#rrggbb|reset]` | **Segunda cor (degradê)** — Pinta o botão play e a barra de progresso com um degradê entre as duas cores. | — |
| `cover-size <px>` | **Tamanho máximo da capa** — Lado máximo da capa no palco, em pixels. | — |
| `opacity <0.3-1>` | **Transparência da janela** — Transparência da janela inteira (0,3 a 1). | — |
| `icon-stroke <1.0-3.0>` | **Traço dos ícones** — Espessura do traço dos ícones vetoriais (1,0 fino … 3,0 grosso). | — |

## Arquivos

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `open-url [url]` | **Abrir URL…** — Abre um endereço http/https/rtsp/mms; sem argumento, pergunta. | `Ctrl+U` |
| `open-files` | **Abrir arquivos…** — Abre o seletor de arquivos e toca o primeiro escolhido. | `Ctrl+O` |
| `open <caminho> [...]` | **Abrir caminhos** — Adiciona caminhos (arquivos, pastas, playlists ou URLs) e toca o primeiro. | — |
| `open-folder` | **Abrir pasta…** — Abre uma pasta inteira (com subpastas) em ordem natural. | `Ctrl+Shift+O` |
| `enqueue <caminho> [...]` | **Adicionar à fila** — Adiciona caminhos ao fim da fila sem interromper o que está tocando. | — |
| `copy-path` | **Copiar caminho** — Copia o caminho do arquivo atual para a área de transferência. | — |
| `copy-timestamp` | **Copiar tempo atual** — Copia o tempo atual (mm:ss) para a área de transferência. | `Ctrl+Shift+C` |
| `reveal-in-folder` | **Mostrar na pasta** — Abre o Explorer com o arquivo atual selecionado. | `Ctrl+E` |

## Capítulos

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `chapter-prev` | **Capítulo anterior** — Volta ao início do capítulo; se já estiver no começo, vai ao anterior. | `Ctrl+Left`, `PgUp` |
| `chapter <n>` | **Ir para capítulo** — Salta para o capítulo de número n (começa em 1). | — |
| `chapter-next` | **Próximo capítulo** — Pula para o início do próximo capítulo. | `Ctrl+Right`, `PgDown` |

## Fila

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `shuffle [on|off]` | **Aleatório** — Liga/desliga a ordem aleatória; aceita on ou off explicitamente. | `Shift+R` |
| `playlist-load [arquivo]` | **Carregar playlist…** — Carrega M3U, M3U8 ou PLS e começa a tocar. | `Ctrl+L` |
| `playlist-clear` | **Limpar fila** — Esvazia a fila e para a reprodução. | `Ctrl+Shift+Del` |
| `playlist-sort [natural|name|path|reverse|random]` | **Ordenar fila** — Ordena a fila: natural (Cap 2 antes de Cap 10), name, path, reverse ou random. | — |
| `playlist-remove` | **Remover selecionados** — Remove os itens selecionados na fila. | `Del` |
| `repeat [off|all|one|cycle]` | **Repetir** — off = sem repetição · all = toda a fila · one = faixa atual · cycle = alterna. | `R` |
| `playlist-save [arquivo]` | **Salvar playlist…** — Salva a fila em M3U8 (pergunta o arquivo se não informado). | `Ctrl+S` |

## Interface

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `docs [index|manual|comandos|dicionario|protocolo|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]` | **Abrir documentação** — Documentar é viver: abre o guia pedido (local ou no GitHub). | — |
| `help-keys` | **Atalhos de teclado** — Lista todos os atalhos do seu keymap, agrupados por categoria. | `F1` |
| `menubar-toggle` | **Barra de menus** — Mostra ou esconde a barra de menus. | `F10` |
| `sidebar-toggle` | **Barra lateral** — Mostra ou esconde a barra lateral (Fila, Capítulos, Marcadores). | `F9` |
| `accent <#rrggbb|reset>` | **Cor de destaque** — Troca a cor de destaque de qualquer tema; reset volta à cor do tema. | — |
| `dictionary [comando|chave|tema|nome]` | **Dicionário** — Sem argumento, abre o Dicionário do ReproDoctor. Com um termo (comando, chave de configuração, tema ou nome), mostra o resumo da entrada na tela, como uma glosa. | `Shift+F1` |
| `keymap-editor` | **Editor de atalhos…** — Abre o editor visual de atalhos, com gravação de teclas e detecção de conflitos. | `Ctrl+Shift+K` |
| `ui-zoom <±delta|valor>` | **Escala da interface** — Escala as fontes da interface: +0.1, -0.1 ou um valor absoluto (0,7 a 2). | `Ctrl+=`, `Ctrl+-`, `Ctrl+0` |
| `info` | **Informações da mídia** — Mostra título, posição, velocidade e motor no OSD. | `I` |
| `mini-toggle` | **Modo mini** — Modo mini: só a barra de controles, numa janela estreita. | `F8` |
| `osd <texto>` | **Mostrar mensagem** — Mostra uma mensagem flutuante — útil para dar retorno em macros. | — |
| `palette` | **Paleta de comandos** — Abre a paleta de comandos: busque por nome ou digite um comando com argumentos. | `Ctrl+K`, `Ctrl+Shift+P` |
| `preferences` | **Preferências…** — Abre as preferências (reprodução, timer, aparência, sistema). | `Ctrl+,` |
| `theme-cycle` | **Próximo tema** — Passa para o próximo tema da lista. | `Ctrl+Alt+T` |
| `fullscreen-exit` | **Sair da tela cheia / mini** — Sai da tela cheia ou do modo mini e devolve o teclado aos atalhos. | `Esc` |
| `on-top-toggle` | **Sempre no topo** — Mantém a janela acima das outras. | `Ctrl+Shift+T` |
| `about` | **Sobre** — Versão, motor em uso, contagem de comandos, atalhos e temas. | — |
| `fullscreen` | **Tela cheia** — Alterna a tela cheia; os controles somem quando o mouse para sobre um vídeo. | `F`, `F11` |
| `theme <nome>` | **Tema** — Aplica um tema pelo nome (embutido, público ou seu). Use aspas se houver espaço. | — |

## Marcadores

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `bookmark-add [rótulo]` | **Adicionar marcador** — Marca a posição atual; sem rótulo, pergunta (sugere o nome do capítulo). | `B` |
| `bookmark-prev` | **Marcador anterior** — Salta para o marcador anterior deste arquivo. | `Alt+B` |
| `bookmark-next` | **Próximo marcador** — Salta para o próximo marcador deste arquivo (volta ao primeiro no fim). | `Shift+B` |
| `ab-loop` | **Repetição A-B** — 1º uso marca A, 2º marca B, 3º desliga. | `Shift+L` |

## Reprodução

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `skip-forward` | **Avançar (preferência)** — Avança o número de segundos definido em skip_forward (padrão 30). | `Right` |
| `prev` | **Faixa anterior** — Volta ao início da faixa; se já estiver nos primeiros 5 s, vai para a anterior. | `Media Previous`, `P` |
| `goto-time` | **Ir para o tempo…** — Pergunta um tempo (hh:mm:ss, mm:ss, segundos ou %) e salta para ele. | `Ctrl+G` |
| `seek-to <tempo|%>` | **Ir para posição** — Posição absoluta: 90, 1:30, 1:02:03 ou 50%. | `Ctrl+R`, `Home`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9` |
| `stop` | **Parar** — Para e volta ao início, guardando a posição para retomar depois. | `Media Stop`, `S` |
| `pause` | **Pausar** — Pausa sem perder a posição. | — |
| `next` | **Próxima faixa** — Vai para o próximo item da fila (respeita aleatório e repetir). | `Media Next`, `N` |
| `play` | **Reproduzir** — Toca (ou retoma) a mídia atual. | — |
| `play-pause` | **Reproduzir / pausar** — Alterna entre tocar e pausar. Sem nada carregado, abre o seletor de arquivos. | `Space`, `K`, `Toggle Media Play/Pause`, `Media Play` |
| `seek <±segundos>` | **Saltar (relativo)** — Salta N segundos para frente (+) ou para trás (-). Aceita mm:ss. | `J`, `L`, `Shift+Left`, `Shift+Right`, `Alt+Left`, `Alt+Right` |
| `play-index <n>` | **Tocar item da fila** — Toca o n-ésimo item da fila (começa em 1). | — |
| `skip-back` | **Voltar (preferência)** — Volta o número de segundos definido em skip_back (padrão 10). | `Left` |

## Sistema

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `config-open [folder|keymap|qss|settings|themes|plugins]` | **Abrir configuração** — Abre a pasta do usuário ou um dos arquivos de configuração no editor. | — |
| `set <chave> <valor-json>` | **Alterar preferência** — Edita qualquer chave do settings.json. Ex.: set skip_back 15 | — |
| `toggle <chave>` | **Alternar preferência** — Inverte uma preferência booleana. Ex.: toggle osd | — |
| `bind <tecla> <comando...>` | **Criar atalho** — Ex.: bind F12 "speed 1; osd Normal". Grava no keymap.conf. | — |
| `theme-export [nome]` | **Exportar tema** — Grava o tema atual como .json editável na pasta de temas. | — |
| `config-reload` | **Recarregar configuração** — Relê keymap.conf, temas, user.qss e plugins. | `F5` |
| `unbind <tecla>` | **Remover atalho** — Remove uma tecla do keymap.conf e recarrega os atalhos. | — |
| `quit` | **Sair** — Salva tudo e fecha o programa (mesmo com 'fechar para a bandeja' ligado). | `Ctrl+Q` |

## Timer

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `sleep-off` | **Timer: desligar** — Desliga o timer e restaura o volume, se estava em fade. | `Ctrl+T, 0` |
| `sleep-extend [minutos]` | **Timer: estender** — Acrescenta minutos ao timer (padrão 5); se desligado, liga com esse tempo. | `Shift+T` |
| `sleep-end-track` | **Timer: fim da faixa** — Pausa quando a faixa atual terminar, sem avançar a fila. | `Ctrl+T, F` |
| `sleep-end-chapter` | **Timer: fim do capítulo** — Pausa ao fim do capítulo atual (precisa de capítulos). | `Ctrl+T, C` |
| `sleep-toggle` | **Timer: ligar/desligar** — Liga com a última duração usada, ou desliga. | `T` |
| `sleep <minutos>` | **Timer: minutos** — Pausa depois de N minutos de reprodução (aceita frações: sleep 0.5 = 30 s). | `Ctrl+T, 1`, `Ctrl+T, 3`, `Ctrl+T, 4`, `Ctrl+T, 6`, `Ctrl+T, 9` |
| `sleep-dialog` | **Timer: personalizado…** — Pergunta a quantidade de minutos. | — |
| `sleep-at <hh:mm>` | **Timer: às hh:mm** — Pausa num horário do relógio (conta mesmo pausado). | — |

## Velocidade

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `speed-cycle <v1> <v2> [...]` | **Alternar entre velocidades** — Avança para o próximo valor da lista; sem lista, usa speed_presets. | `Ctrl+Shift+S` |
| `speed <valor>` | **Definir velocidade** — De 0,25× a 4×. O padrão de fábrica é 1× (ajuste em default_speed). | `Alt+1`, `Alt+2`, `Alt+3`, `Alt+4`, `Alt+5`, `Alt+6`, `Ctrl+Alt+N`, `Ctrl+Alt+F` |
| `speed-mul <fator>` | **Multiplicar velocidade** — Multiplica a velocidade. Ex.: speed-mul 2 dobra; speed-mul 0.5 reduz à metade. | `{`, `}` |
| `speed-step [±n]` | **Passo de velocidade** — Anda n passos de speed_step (padrão 0,05). Ex.: speed-step +2 | `[`, `]` |
| `speed-add <±delta>` | **Somar à velocidade** — Soma (ou subtrai) um valor à velocidade atual. Ex.: speed-add -0.1 | — |
| `speed-reset` | **Velocidade padrão** — Volta à velocidade padrão (default_speed, 1× de fábrica). | `Backspace` |
| `speed-dialog` | **Velocidade personalizada…** — Abre uma caixa para digitar a velocidade exata. | — |

## Volume

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `volume <0-200>` | **Definir volume** — Define o volume absoluto. Até 200% com o motor VLC; até 100% no Media Foundation. | — |
| `mute` | **Mudo** — Liga ou desliga o mudo, preservando o volume. | `M` |
| `volume-step [±n]` | **Passo de volume** — Anda n passos de volume_step (padrão 5%). | `Up`, `Down` |
| `volume-add <±n>` | **Somar ao volume** — Soma (ou subtrai) pontos percentuais ao volume. | — |

## Vídeo

| Comando | O que faz | Teclas padrão |
|---|---|---|
| `aspect-cycle` | **Alternar proporção** — Alterna entre as proporções comuns (motor VLC). | `A` |
| `sub-delay <±ms>` | **Atraso da legenda** — Atrasa (+) ou adianta (−) a legenda em milissegundos (motor VLC). | `Z`, `X` |
| `audio-delay <±ms>` | **Atraso do áudio** — Atrasa (+) ou adianta (−) o áudio em milissegundos (motor VLC). | `Ctrl+Z`, `Ctrl+X` |
| `snapshot` | **Capturar imagem** — Salva o quadro atual do vídeo em PNG na pasta Imagens. | `Ctrl+P` |
| `sub-load [arquivo]` | **Carregar legenda…** — Carrega uma legenda externa (.srt, .ass, .vtt…). Arrastar o arquivo também funciona. | — |
| `equalizer <n|off>` | **Equalizador** — Aplica um preset do equalizador pelo número, ou off (motor VLC). | — |
| `aspect <16:9|4:3|...|reset>` | **Proporção da imagem** — Força uma proporção de imagem; reset volta à automática (motor VLC). | — |
| `audio-cycle` | **Próxima faixa de áudio** — Passa para a próxima faixa de áudio — útil em filmes dublados (motor VLC). | `Shift+A` |
| `sub-cycle` | **Próxima legenda** — Passa para a próxima legenda (motor VLC). | `V` |

## Sintaxe

- Vários comandos numa linha: `speed 1; volume 60; osd "pronto"`
- Tempos: `90`, `1:30`, `1:02:03`, `50%`, `+10`, `-5`
- Teclas com acorde: `Ctrl+T, 3` (até 4 teclas)
