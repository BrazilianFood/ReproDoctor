// Gerado por tools/gen_docs.py — não edite à mão.
window.RD = {
 "version": "2.2.0",
 "author": "Faber · Claude Opus 5.5",
 "commands": [
  {
   "id": "radius",
   "title": "Arredondamento",
   "category": "Aparência",
   "args": "<0-28|reset>",
   "doc": "Arredondamento dos cantos em px, para qualquer tema; reset volta ao do tema."
  },
  {
   "id": "glow",
   "title": "Brilho da cor no palco",
   "category": "Aparência",
   "args": "<0-120>",
   "doc": "Intensidade do brilho da cor de destaque no palco (0 desliga)."
  },
  {
   "id": "density",
   "title": "Densidade",
   "category": "Aparência",
   "args": "<compact|normal|comfortable>",
   "doc": "Espaçamento das listas e botões: compact, normal ou comfortable."
  },
  {
   "id": "backdrop-blur",
   "title": "Desfoque do fundo",
   "category": "Aparência",
   "args": "<0-100>",
   "doc": "Quanto desfocar a capa ou o papel de parede no fundo do palco (0 = nítido)."
  },
  {
   "id": "title-scale",
   "title": "Escala dos títulos",
   "category": "Aparência",
   "args": "<0.6-2>",
   "doc": "Tamanho dos títulos em serifa, relativo ao padrão."
  },
  {
   "id": "backdrop",
   "title": "Fundo do palco",
   "category": "Aparência",
   "args": "<cover|gradient|image|none>",
   "doc": "cover = capa desfocada; gradient = brilho da cor; image = papel de parede; none = liso."
  },
  {
   "id": "theme-import",
   "title": "Importar tema público",
   "category": "Aparência",
   "args": "[arquivo]",
   "doc": "Converte temas do VS Code (.json), base16/base24 (.yaml) e Windows Terminal (.json) em temas ReproDoctor."
  },
  {
   "id": "backdrop-opacity",
   "title": "Opacidade do fundo",
   "category": "Aparência",
   "args": "<0-1>",
   "doc": "Opacidade da imagem de fundo do palco (0 = invisível, 1 = plena)."
  },
  {
   "id": "wallpaper",
   "title": "Papel de parede",
   "category": "Aparência",
   "args": "[imagem|none]",
   "doc": "Define a imagem de fundo do palco e liga o modo image."
  },
  {
   "id": "appearance-reset",
   "title": "Restaurar aparência",
   "category": "Aparência",
   "args": "",
   "doc": "Volta todas as chaves de aparência avançada ao padrão de fábrica (mantém o tema)."
  },
  {
   "id": "accent2",
   "title": "Segunda cor (degradê)",
   "category": "Aparência",
   "args": "[#rrggbb|reset]",
   "doc": "Pinta o botão play e a barra de progresso com um degradê entre as duas cores."
  },
  {
   "id": "cover-size",
   "title": "Tamanho máximo da capa",
   "category": "Aparência",
   "args": "<px>",
   "doc": "Lado máximo da capa no palco, em pixels."
  },
  {
   "id": "opacity",
   "title": "Transparência da janela",
   "category": "Aparência",
   "args": "<0.3-1>",
   "doc": "Transparência da janela inteira (0,3 a 1)."
  },
  {
   "id": "icon-stroke",
   "title": "Traço dos ícones",
   "category": "Aparência",
   "args": "<1.0-3.0>",
   "doc": "Espessura do traço dos ícones vetoriais (1,0 fino … 3,0 grosso)."
  },
  {
   "id": "open-url",
   "title": "Abrir URL…",
   "category": "Arquivos",
   "args": "[url]",
   "doc": "Abre um endereço http/https/rtsp/mms; sem argumento, pergunta."
  },
  {
   "id": "open-files",
   "title": "Abrir arquivos…",
   "category": "Arquivos",
   "args": "",
   "doc": "Abre o seletor de arquivos e toca o primeiro escolhido."
  },
  {
   "id": "open",
   "title": "Abrir caminhos",
   "category": "Arquivos",
   "args": "<caminho> [...]",
   "doc": "Adiciona caminhos (arquivos, pastas, playlists ou URLs) e toca o primeiro."
  },
  {
   "id": "open-folder",
   "title": "Abrir pasta…",
   "category": "Arquivos",
   "args": "",
   "doc": "Abre uma pasta inteira (com subpastas) em ordem natural."
  },
  {
   "id": "enqueue",
   "title": "Adicionar à fila",
   "category": "Arquivos",
   "args": "<caminho> [...]",
   "doc": "Adiciona caminhos ao fim da fila sem interromper o que está tocando."
  },
  {
   "id": "copy-path",
   "title": "Copiar caminho",
   "category": "Arquivos",
   "args": "",
   "doc": "Copia o caminho do arquivo atual para a área de transferência."
  },
  {
   "id": "copy-timestamp",
   "title": "Copiar tempo atual",
   "category": "Arquivos",
   "args": "",
   "doc": "Copia o tempo atual (mm:ss) para a área de transferência."
  },
  {
   "id": "reveal-in-folder",
   "title": "Mostrar na pasta",
   "category": "Arquivos",
   "args": "",
   "doc": "Abre o Explorer com o arquivo atual selecionado."
  },
  {
   "id": "chapter-prev",
   "title": "Capítulo anterior",
   "category": "Capítulos",
   "args": "",
   "doc": "Volta ao início do capítulo; se já estiver no começo, vai ao anterior."
  },
  {
   "id": "chapter",
   "title": "Ir para capítulo",
   "category": "Capítulos",
   "args": "<n>",
   "doc": "Salta para o capítulo de número n (começa em 1)."
  },
  {
   "id": "chapter-next",
   "title": "Próximo capítulo",
   "category": "Capítulos",
   "args": "",
   "doc": "Pula para o início do próximo capítulo."
  },
  {
   "id": "shuffle",
   "title": "Aleatório",
   "category": "Fila",
   "args": "[on|off]",
   "doc": "Liga/desliga a ordem aleatória; aceita on ou off explicitamente."
  },
  {
   "id": "playlist-load",
   "title": "Carregar playlist…",
   "category": "Fila",
   "args": "[arquivo]",
   "doc": "Carrega M3U, M3U8 ou PLS e começa a tocar."
  },
  {
   "id": "playlist-clear",
   "title": "Limpar fila",
   "category": "Fila",
   "args": "",
   "doc": "Esvazia a fila e para a reprodução."
  },
  {
   "id": "playlist-sort",
   "title": "Ordenar fila",
   "category": "Fila",
   "args": "[natural|name|path|reverse|random]",
   "doc": "Ordena a fila: natural (Cap 2 antes de Cap 10), name, path, reverse ou random."
  },
  {
   "id": "playlist-remove",
   "title": "Remover selecionados",
   "category": "Fila",
   "args": "",
   "doc": "Remove os itens selecionados na fila."
  },
  {
   "id": "repeat",
   "title": "Repetir",
   "category": "Fila",
   "args": "[off|all|one|cycle]",
   "doc": "off = sem repetição · all = toda a fila · one = faixa atual · cycle = alterna."
  },
  {
   "id": "playlist-save",
   "title": "Salvar playlist…",
   "category": "Fila",
   "args": "[arquivo]",
   "doc": "Salva a fila em M3U8 (pergunta o arquivo se não informado)."
  },
  {
   "id": "docs",
   "title": "Abrir documentação",
   "category": "Interface",
   "args": "[index|manual|comandos|dicionario|protocolo|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]",
   "doc": "Documentar é viver: abre o guia pedido (local ou no GitHub)."
  },
  {
   "id": "help-keys",
   "title": "Atalhos de teclado",
   "category": "Interface",
   "args": "",
   "doc": "Lista todos os atalhos do seu keymap, agrupados por categoria."
  },
  {
   "id": "menubar-toggle",
   "title": "Barra de menus",
   "category": "Interface",
   "args": "",
   "doc": "Mostra ou esconde a barra de menus."
  },
  {
   "id": "sidebar-toggle",
   "title": "Barra lateral",
   "category": "Interface",
   "args": "",
   "doc": "Mostra ou esconde a barra lateral (Fila, Capítulos, Marcadores)."
  },
  {
   "id": "accent",
   "title": "Cor de destaque",
   "category": "Interface",
   "args": "<#rrggbb|reset>",
   "doc": "Troca a cor de destaque de qualquer tema; reset volta à cor do tema."
  },
  {
   "id": "dictionary",
   "title": "Dicionário",
   "category": "Interface",
   "args": "[comando|chave|tema|nome]",
   "doc": "Sem argumento, abre o Dicionário do ReproDoctor. Com um termo (comando, chave de configuração, tema ou nome), mostra o resumo da entrada na tela, como uma glosa."
  },
  {
   "id": "keymap-editor",
   "title": "Editor de atalhos…",
   "category": "Interface",
   "args": "",
   "doc": "Abre o editor visual de atalhos, com gravação de teclas e detecção de conflitos."
  },
  {
   "id": "ui-zoom",
   "title": "Escala da interface",
   "category": "Interface",
   "args": "<±delta|valor>",
   "doc": "Escala as fontes da interface: +0.1, -0.1 ou um valor absoluto (0,7 a 2)."
  },
  {
   "id": "info",
   "title": "Informações da mídia",
   "category": "Interface",
   "args": "",
   "doc": "Mostra título, posição, velocidade e motor no OSD."
  },
  {
   "id": "mini-toggle",
   "title": "Modo mini",
   "category": "Interface",
   "args": "",
   "doc": "Modo mini: só a barra de controles, numa janela estreita."
  },
  {
   "id": "osd",
   "title": "Mostrar mensagem",
   "category": "Interface",
   "args": "<texto>",
   "doc": "Mostra uma mensagem flutuante — útil para dar retorno em macros."
  },
  {
   "id": "palette",
   "title": "Paleta de comandos",
   "category": "Interface",
   "args": "",
   "doc": "Abre a paleta de comandos: busque por nome ou digite um comando com argumentos."
  },
  {
   "id": "preferences",
   "title": "Preferências…",
   "category": "Interface",
   "args": "",
   "doc": "Abre as preferências (reprodução, timer, aparência, sistema)."
  },
  {
   "id": "theme-cycle",
   "title": "Próximo tema",
   "category": "Interface",
   "args": "",
   "doc": "Passa para o próximo tema da lista."
  },
  {
   "id": "fullscreen-exit",
   "title": "Sair da tela cheia / mini",
   "category": "Interface",
   "args": "",
   "doc": "Sai da tela cheia ou do modo mini e devolve o teclado aos atalhos."
  },
  {
   "id": "on-top-toggle",
   "title": "Sempre no topo",
   "category": "Interface",
   "args": "",
   "doc": "Mantém a janela acima das outras."
  },
  {
   "id": "about",
   "title": "Sobre",
   "category": "Interface",
   "args": "",
   "doc": "Versão, motor em uso, contagem de comandos, atalhos e temas."
  },
  {
   "id": "fullscreen",
   "title": "Tela cheia",
   "category": "Interface",
   "args": "",
   "doc": "Alterna a tela cheia; os controles somem quando o mouse para sobre um vídeo."
  },
  {
   "id": "theme",
   "title": "Tema",
   "category": "Interface",
   "args": "<nome>",
   "doc": "Aplica um tema pelo nome (embutido, público ou seu). Use aspas se houver espaço."
  },
  {
   "id": "bookmark-add",
   "title": "Adicionar marcador",
   "category": "Marcadores",
   "args": "[rótulo]",
   "doc": "Marca a posição atual; sem rótulo, pergunta (sugere o nome do capítulo)."
  },
  {
   "id": "bookmark-prev",
   "title": "Marcador anterior",
   "category": "Marcadores",
   "args": "",
   "doc": "Salta para o marcador anterior deste arquivo."
  },
  {
   "id": "bookmark-next",
   "title": "Próximo marcador",
   "category": "Marcadores",
   "args": "",
   "doc": "Salta para o próximo marcador deste arquivo (volta ao primeiro no fim)."
  },
  {
   "id": "ab-loop",
   "title": "Repetição A-B",
   "category": "Marcadores",
   "args": "",
   "doc": "1º uso marca A, 2º marca B, 3º desliga."
  },
  {
   "id": "skip-forward",
   "title": "Avançar (preferência)",
   "category": "Reprodução",
   "args": "",
   "doc": "Avança o número de segundos definido em skip_forward (padrão 30)."
  },
  {
   "id": "prev",
   "title": "Faixa anterior",
   "category": "Reprodução",
   "args": "",
   "doc": "Volta ao início da faixa; se já estiver nos primeiros 5 s, vai para a anterior."
  },
  {
   "id": "goto-time",
   "title": "Ir para o tempo…",
   "category": "Reprodução",
   "args": "",
   "doc": "Pergunta um tempo (hh:mm:ss, mm:ss, segundos ou %) e salta para ele."
  },
  {
   "id": "seek-to",
   "title": "Ir para posição",
   "category": "Reprodução",
   "args": "<tempo|%>",
   "doc": "Posição absoluta: 90, 1:30, 1:02:03 ou 50%."
  },
  {
   "id": "stop",
   "title": "Parar",
   "category": "Reprodução",
   "args": "",
   "doc": "Para e volta ao início, guardando a posição para retomar depois."
  },
  {
   "id": "pause",
   "title": "Pausar",
   "category": "Reprodução",
   "args": "",
   "doc": "Pausa sem perder a posição."
  },
  {
   "id": "next",
   "title": "Próxima faixa",
   "category": "Reprodução",
   "args": "",
   "doc": "Vai para o próximo item da fila (respeita aleatório e repetir)."
  },
  {
   "id": "play",
   "title": "Reproduzir",
   "category": "Reprodução",
   "args": "",
   "doc": "Toca (ou retoma) a mídia atual."
  },
  {
   "id": "play-pause",
   "title": "Reproduzir / pausar",
   "category": "Reprodução",
   "args": "",
   "doc": "Alterna entre tocar e pausar. Sem nada carregado, abre o seletor de arquivos."
  },
  {
   "id": "seek",
   "title": "Saltar (relativo)",
   "category": "Reprodução",
   "args": "<±segundos>",
   "doc": "Salta N segundos para frente (+) ou para trás (-). Aceita mm:ss."
  },
  {
   "id": "play-index",
   "title": "Tocar item da fila",
   "category": "Reprodução",
   "args": "<n>",
   "doc": "Toca o n-ésimo item da fila (começa em 1)."
  },
  {
   "id": "skip-back",
   "title": "Voltar (preferência)",
   "category": "Reprodução",
   "args": "",
   "doc": "Volta o número de segundos definido em skip_back (padrão 10)."
  },
  {
   "id": "config-open",
   "title": "Abrir configuração",
   "category": "Sistema",
   "args": "[folder|keymap|qss|settings|themes|plugins]",
   "doc": "Abre a pasta do usuário ou um dos arquivos de configuração no editor."
  },
  {
   "id": "set",
   "title": "Alterar preferência",
   "category": "Sistema",
   "args": "<chave> <valor-json>",
   "doc": "Edita qualquer chave do settings.json. Ex.: set skip_back 15"
  },
  {
   "id": "toggle",
   "title": "Alternar preferência",
   "category": "Sistema",
   "args": "<chave>",
   "doc": "Inverte uma preferência booleana. Ex.: toggle osd"
  },
  {
   "id": "bind",
   "title": "Criar atalho",
   "category": "Sistema",
   "args": "<tecla> <comando...>",
   "doc": "Ex.: bind F12 \"speed 1; osd Normal\". Grava no keymap.conf."
  },
  {
   "id": "theme-export",
   "title": "Exportar tema",
   "category": "Sistema",
   "args": "[nome]",
   "doc": "Grava o tema atual como .json editável na pasta de temas."
  },
  {
   "id": "config-reload",
   "title": "Recarregar configuração",
   "category": "Sistema",
   "args": "",
   "doc": "Relê keymap.conf, temas, user.qss e plugins."
  },
  {
   "id": "unbind",
   "title": "Remover atalho",
   "category": "Sistema",
   "args": "<tecla>",
   "doc": "Remove uma tecla do keymap.conf e recarrega os atalhos."
  },
  {
   "id": "quit",
   "title": "Sair",
   "category": "Sistema",
   "args": "",
   "doc": "Salva tudo e fecha o programa (mesmo com 'fechar para a bandeja' ligado)."
  },
  {
   "id": "sleep-off",
   "title": "Timer: desligar",
   "category": "Timer",
   "args": "",
   "doc": "Desliga o timer e restaura o volume, se estava em fade."
  },
  {
   "id": "sleep-extend",
   "title": "Timer: estender",
   "category": "Timer",
   "args": "[minutos]",
   "doc": "Acrescenta minutos ao timer (padrão 5); se desligado, liga com esse tempo."
  },
  {
   "id": "sleep-end-track",
   "title": "Timer: fim da faixa",
   "category": "Timer",
   "args": "",
   "doc": "Pausa quando a faixa atual terminar, sem avançar a fila."
  },
  {
   "id": "sleep-end-chapter",
   "title": "Timer: fim do capítulo",
   "category": "Timer",
   "args": "",
   "doc": "Pausa ao fim do capítulo atual (precisa de capítulos)."
  },
  {
   "id": "sleep-toggle",
   "title": "Timer: ligar/desligar",
   "category": "Timer",
   "args": "",
   "doc": "Liga com a última duração usada, ou desliga."
  },
  {
   "id": "sleep",
   "title": "Timer: minutos",
   "category": "Timer",
   "args": "<minutos>",
   "doc": "Pausa depois de N minutos de reprodução (aceita frações: sleep 0.5 = 30 s)."
  },
  {
   "id": "sleep-dialog",
   "title": "Timer: personalizado…",
   "category": "Timer",
   "args": "",
   "doc": "Pergunta a quantidade de minutos."
  },
  {
   "id": "sleep-at",
   "title": "Timer: às hh:mm",
   "category": "Timer",
   "args": "<hh:mm>",
   "doc": "Pausa num horário do relógio (conta mesmo pausado)."
  },
  {
   "id": "speed-cycle",
   "title": "Alternar entre velocidades",
   "category": "Velocidade",
   "args": "<v1> <v2> [...]",
   "doc": "Avança para o próximo valor da lista; sem lista, usa speed_presets."
  },
  {
   "id": "speed",
   "title": "Definir velocidade",
   "category": "Velocidade",
   "args": "<valor>",
   "doc": "De 0,25× a 4×. O padrão de fábrica é 1× (ajuste em default_speed)."
  },
  {
   "id": "speed-mul",
   "title": "Multiplicar velocidade",
   "category": "Velocidade",
   "args": "<fator>",
   "doc": "Multiplica a velocidade. Ex.: speed-mul 2 dobra; speed-mul 0.5 reduz à metade."
  },
  {
   "id": "speed-step",
   "title": "Passo de velocidade",
   "category": "Velocidade",
   "args": "[±n]",
   "doc": "Anda n passos de speed_step (padrão 0,05). Ex.: speed-step +2"
  },
  {
   "id": "speed-add",
   "title": "Somar à velocidade",
   "category": "Velocidade",
   "args": "<±delta>",
   "doc": "Soma (ou subtrai) um valor à velocidade atual. Ex.: speed-add -0.1"
  },
  {
   "id": "speed-reset",
   "title": "Velocidade padrão",
   "category": "Velocidade",
   "args": "",
   "doc": "Volta à velocidade padrão (default_speed, 1× de fábrica)."
  },
  {
   "id": "speed-dialog",
   "title": "Velocidade personalizada…",
   "category": "Velocidade",
   "args": "",
   "doc": "Abre uma caixa para digitar a velocidade exata."
  },
  {
   "id": "volume",
   "title": "Definir volume",
   "category": "Volume",
   "args": "<0-200>",
   "doc": "Define o volume absoluto. Até 200% com o motor VLC; até 100% no Media Foundation."
  },
  {
   "id": "mute",
   "title": "Mudo",
   "category": "Volume",
   "args": "",
   "doc": "Liga ou desliga o mudo, preservando o volume."
  },
  {
   "id": "volume-step",
   "title": "Passo de volume",
   "category": "Volume",
   "args": "[±n]",
   "doc": "Anda n passos de volume_step (padrão 5%)."
  },
  {
   "id": "volume-add",
   "title": "Somar ao volume",
   "category": "Volume",
   "args": "<±n>",
   "doc": "Soma (ou subtrai) pontos percentuais ao volume."
  },
  {
   "id": "aspect-cycle",
   "title": "Alternar proporção",
   "category": "Vídeo",
   "args": "",
   "doc": "Alterna entre as proporções comuns (motor VLC)."
  },
  {
   "id": "sub-delay",
   "title": "Atraso da legenda",
   "category": "Vídeo",
   "args": "<±ms>",
   "doc": "Atrasa (+) ou adianta (−) a legenda em milissegundos (motor VLC)."
  },
  {
   "id": "audio-delay",
   "title": "Atraso do áudio",
   "category": "Vídeo",
   "args": "<±ms>",
   "doc": "Atrasa (+) ou adianta (−) o áudio em milissegundos (motor VLC)."
  },
  {
   "id": "snapshot",
   "title": "Capturar imagem",
   "category": "Vídeo",
   "args": "",
   "doc": "Salva o quadro atual do vídeo em PNG na pasta Imagens."
  },
  {
   "id": "sub-load",
   "title": "Carregar legenda…",
   "category": "Vídeo",
   "args": "[arquivo]",
   "doc": "Carrega uma legenda externa (.srt, .ass, .vtt…). Arrastar o arquivo também funciona."
  },
  {
   "id": "equalizer",
   "title": "Equalizador",
   "category": "Vídeo",
   "args": "<n|off>",
   "doc": "Aplica um preset do equalizador pelo número, ou off (motor VLC)."
  },
  {
   "id": "aspect",
   "title": "Proporção da imagem",
   "category": "Vídeo",
   "args": "<16:9|4:3|...|reset>",
   "doc": "Força uma proporção de imagem; reset volta à automática (motor VLC)."
  },
  {
   "id": "audio-cycle",
   "title": "Próxima faixa de áudio",
   "category": "Vídeo",
   "args": "",
   "doc": "Passa para a próxima faixa de áudio — útil em filmes dublados (motor VLC)."
  },
  {
   "id": "sub-cycle",
   "title": "Próxima legenda",
   "category": "Vídeo",
   "args": "",
   "doc": "Passa para a próxima legenda (motor VLC)."
  }
 ],
 "keymap": [
  {
   "key": "Space",
   "line": "play-pause"
  },
  {
   "key": "K",
   "line": "play-pause"
  },
  {
   "key": "Toggle Media Play/Pause",
   "line": "play-pause"
  },
  {
   "key": "Media Play",
   "line": "play-pause"
  },
  {
   "key": "Media Stop",
   "line": "stop"
  },
  {
   "key": "Media Next",
   "line": "next"
  },
  {
   "key": "Media Previous",
   "line": "prev"
  },
  {
   "key": "S",
   "line": "stop"
  },
  {
   "key": "N",
   "line": "next"
  },
  {
   "key": "P",
   "line": "prev"
  },
  {
   "key": "Ctrl+R",
   "line": "seek-to 0"
  },
  {
   "key": "Left",
   "line": "skip-back"
  },
  {
   "key": "Right",
   "line": "skip-forward"
  },
  {
   "key": "J",
   "line": "seek -10"
  },
  {
   "key": "L",
   "line": "seek +10"
  },
  {
   "key": "Shift+Left",
   "line": "seek -5"
  },
  {
   "key": "Shift+Right",
   "line": "seek +5"
  },
  {
   "key": "Alt+Left",
   "line": "seek -60"
  },
  {
   "key": "Alt+Right",
   "line": "seek +60"
  },
  {
   "key": "Home",
   "line": "seek-to 0"
  },
  {
   "key": "1",
   "line": "seek-to 10%"
  },
  {
   "key": "2",
   "line": "seek-to 20%"
  },
  {
   "key": "3",
   "line": "seek-to 30%"
  },
  {
   "key": "4",
   "line": "seek-to 40%"
  },
  {
   "key": "5",
   "line": "seek-to 50%"
  },
  {
   "key": "6",
   "line": "seek-to 60%"
  },
  {
   "key": "7",
   "line": "seek-to 70%"
  },
  {
   "key": "8",
   "line": "seek-to 80%"
  },
  {
   "key": "9",
   "line": "seek-to 90%"
  },
  {
   "key": "Ctrl+G",
   "line": "goto-time"
  },
  {
   "key": "Ctrl+Left",
   "line": "chapter-prev"
  },
  {
   "key": "Ctrl+Right",
   "line": "chapter-next"
  },
  {
   "key": "PgUp",
   "line": "chapter-prev"
  },
  {
   "key": "PgDown",
   "line": "chapter-next"
  },
  {
   "key": "[",
   "line": "speed-step -1"
  },
  {
   "key": "]",
   "line": "speed-step +1"
  },
  {
   "key": "{",
   "line": "speed-mul 0.5"
  },
  {
   "key": "}",
   "line": "speed-mul 2"
  },
  {
   "key": "Backspace",
   "line": "speed-reset"
  },
  {
   "key": "Alt+1",
   "line": "speed 0.5"
  },
  {
   "key": "Alt+2",
   "line": "speed 0.75"
  },
  {
   "key": "Alt+3",
   "line": "speed 1"
  },
  {
   "key": "Alt+4",
   "line": "speed 1.25"
  },
  {
   "key": "Alt+5",
   "line": "speed 1.5"
  },
  {
   "key": "Alt+6",
   "line": "speed 2"
  },
  {
   "key": "Ctrl+Shift+S",
   "line": "speed-cycle 0.5 0.75 1 1.5 2"
  },
  {
   "key": "Up",
   "line": "volume-step +1"
  },
  {
   "key": "Down",
   "line": "volume-step -1"
  },
  {
   "key": "M",
   "line": "mute"
  },
  {
   "key": "T",
   "line": "sleep-toggle"
  },
  {
   "key": "Shift+T",
   "line": "sleep-extend 5"
  },
  {
   "key": "Ctrl+T, 1",
   "line": "sleep 15"
  },
  {
   "key": "Ctrl+T, 3",
   "line": "sleep 30"
  },
  {
   "key": "Ctrl+T, 4",
   "line": "sleep 45"
  },
  {
   "key": "Ctrl+T, 6",
   "line": "sleep 60"
  },
  {
   "key": "Ctrl+T, 9",
   "line": "sleep 90"
  },
  {
   "key": "Ctrl+T, F",
   "line": "sleep-end-track"
  },
  {
   "key": "Ctrl+T, C",
   "line": "sleep-end-chapter"
  },
  {
   "key": "Ctrl+T, 0",
   "line": "sleep-off"
  },
  {
   "key": "B",
   "line": "bookmark-add"
  },
  {
   "key": "Shift+B",
   "line": "bookmark-next"
  },
  {
   "key": "Alt+B",
   "line": "bookmark-prev"
  },
  {
   "key": "Shift+L",
   "line": "ab-loop"
  },
  {
   "key": "R",
   "line": "repeat cycle"
  },
  {
   "key": "Shift+R",
   "line": "shuffle"
  },
  {
   "key": "Ctrl+O",
   "line": "open-files"
  },
  {
   "key": "Ctrl+Shift+O",
   "line": "open-folder"
  },
  {
   "key": "Ctrl+U",
   "line": "open-url"
  },
  {
   "key": "Ctrl+S",
   "line": "playlist-save"
  },
  {
   "key": "Ctrl+L",
   "line": "playlist-load"
  },
  {
   "key": "Del",
   "line": "playlist-remove"
  },
  {
   "key": "Ctrl+Shift+Del",
   "line": "playlist-clear"
  },
  {
   "key": "Ctrl+E",
   "line": "reveal-in-folder"
  },
  {
   "key": "Ctrl+Shift+C",
   "line": "copy-timestamp"
  },
  {
   "key": "Ctrl+Q",
   "line": "quit"
  },
  {
   "key": "Ctrl+K",
   "line": "palette"
  },
  {
   "key": "Ctrl+Shift+P",
   "line": "palette"
  },
  {
   "key": "F1",
   "line": "help-keys"
  },
  {
   "key": "Shift+F1",
   "line": "dictionary"
  },
  {
   "key": "F",
   "line": "fullscreen"
  },
  {
   "key": "F11",
   "line": "fullscreen"
  },
  {
   "key": "Esc",
   "line": "fullscreen-exit"
  },
  {
   "key": "F8",
   "line": "mini-toggle"
  },
  {
   "key": "F9",
   "line": "sidebar-toggle"
  },
  {
   "key": "F10",
   "line": "menubar-toggle"
  },
  {
   "key": "Ctrl+Shift+T",
   "line": "on-top-toggle"
  },
  {
   "key": "Ctrl+,",
   "line": "preferences"
  },
  {
   "key": "Ctrl+Shift+K",
   "line": "keymap-editor"
  },
  {
   "key": "Ctrl+Alt+T",
   "line": "theme-cycle"
  },
  {
   "key": "Ctrl+=",
   "line": "ui-zoom +0.1"
  },
  {
   "key": "Ctrl+-",
   "line": "ui-zoom -0.1"
  },
  {
   "key": "Ctrl+0",
   "line": "ui-zoom 1"
  },
  {
   "key": "F5",
   "line": "config-reload"
  },
  {
   "key": "I",
   "line": "info"
  },
  {
   "key": "Ctrl+P",
   "line": "snapshot"
  },
  {
   "key": "V",
   "line": "sub-cycle"
  },
  {
   "key": "Shift+A",
   "line": "audio-cycle"
  },
  {
   "key": "Z",
   "line": "sub-delay -100"
  },
  {
   "key": "X",
   "line": "sub-delay +100"
  },
  {
   "key": "Ctrl+Z",
   "line": "audio-delay -50"
  },
  {
   "key": "Ctrl+X",
   "line": "audio-delay +50"
  },
  {
   "key": "A",
   "line": "aspect-cycle"
  },
  {
   "key": "Ctrl+Alt+N",
   "line": "speed 0.75; volume 50; sleep 20; osd \"Modo noite\""
  },
  {
   "key": "Ctrl+Alt+F",
   "line": "speed 1.5; osd \"Modo foco\""
  }
 ],
 "themes": {
  "Grafite": {
   "bg": "#101113",
   "surface": "#16171a",
   "surface2": "#1e1f23",
   "elevated": "#24262b",
   "border": "#2b2d33",
   "text": "#ece8e1",
   "muted": "#8f8a83",
   "accent": "#d9a85b",
   "on_accent": "#1a140b",
   "dark": true
  },
  "Meia-noite": {
   "bg": "#0a0f1d",
   "surface": "#0f1628",
   "surface2": "#151e35",
   "elevated": "#1b2642",
   "border": "#24304d",
   "text": "#e6ecff",
   "muted": "#8592b5",
   "accent": "#7cc4ff",
   "on_accent": "#06121f",
   "dark": true
  },
  "Marfim": {
   "bg": "#f4efe6",
   "surface": "#fbf8f2",
   "surface2": "#efe8dc",
   "elevated": "#ffffff",
   "border": "#ddd4c3",
   "text": "#26221c",
   "muted": "#7d7467",
   "accent": "#9b5c2e",
   "on_accent": "#ffffff",
   "dark": false
  },
  "Sépia": {
   "bg": "#241c15",
   "surface": "#2c231a",
   "surface2": "#352a20",
   "elevated": "#3e3126",
   "border": "#4a3b2e",
   "text": "#f2e5cf",
   "muted": "#b39d80",
   "accent": "#e9a35c",
   "on_accent": "#24180c",
   "dark": true
  },
  "OLED": {
   "bg": "#000000",
   "surface": "#060606",
   "surface2": "#0e0e0e",
   "elevated": "#161616",
   "border": "#202020",
   "text": "#f3f3f3",
   "muted": "#8a8a8a",
   "accent": "#5eead4",
   "on_accent": "#00201b",
   "dark": true
  },
  "Floresta": {
   "bg": "#0e1411",
   "surface": "#131b17",
   "surface2": "#1a241f",
   "elevated": "#202c26",
   "border": "#2a3832",
   "text": "#e4efe8",
   "muted": "#87a092",
   "accent": "#8fd19e",
   "on_accent": "#0b1a10",
   "dark": true
  },
  "Dracula": {
   "bg": "#21222c",
   "surface": "#282a36",
   "surface2": "#2f3241",
   "elevated": "#343746",
   "border": "#44475a",
   "text": "#f8f8f2",
   "muted": "#9aa3d0",
   "accent": "#bd93f9",
   "on_accent": "#21222c",
   "dark": true
  },
  "Nord": {
   "bg": "#2e3440",
   "surface": "#3b4252",
   "surface2": "#434c5e",
   "elevated": "#4c566a",
   "border": "#4c566a",
   "text": "#eceff4",
   "muted": "#a7b0c2",
   "accent": "#88c0d0",
   "on_accent": "#2e3440",
   "dark": true
  },
  "Gruvbox": {
   "bg": "#1d2021",
   "surface": "#282828",
   "surface2": "#32302f",
   "elevated": "#3c3836",
   "border": "#504945",
   "text": "#ebdbb2",
   "muted": "#a89984",
   "accent": "#fabd2f",
   "on_accent": "#282828",
   "dark": true
  },
  "Solarized Escuro": {
   "bg": "#002b36",
   "surface": "#073642",
   "surface2": "#0b3f4c",
   "elevated": "#0f4654",
   "border": "#1b5361",
   "text": "#93a1a1",
   "muted": "#6c8890",
   "accent": "#268bd2",
   "on_accent": "#fdf6e3",
   "dark": true
  },
  "Solarized Claro": {
   "bg": "#eee8d5",
   "surface": "#fdf6e3",
   "surface2": "#f4eddb",
   "elevated": "#fffbf0",
   "border": "#ddd6c1",
   "text": "#073642",
   "muted": "#657b83",
   "accent": "#268bd2",
   "on_accent": "#fdf6e3",
   "dark": false
  },
  "Catppuccin Mocha": {
   "bg": "#181825",
   "surface": "#1e1e2e",
   "surface2": "#313244",
   "elevated": "#313244",
   "border": "#45475a",
   "text": "#cdd6f4",
   "muted": "#a6adc8",
   "accent": "#cba6f7",
   "on_accent": "#1e1e2e",
   "dark": true
  },
  "Catppuccin Latte": {
   "bg": "#e6e9ef",
   "surface": "#eff1f5",
   "surface2": "#dce0e8",
   "elevated": "#ffffff",
   "border": "#ccd0da",
   "text": "#4c4f69",
   "muted": "#6c6f85",
   "accent": "#8839ef",
   "on_accent": "#ffffff",
   "dark": false
  },
  "Tokyo Night": {
   "bg": "#16161e",
   "surface": "#1a1b26",
   "surface2": "#24283b",
   "elevated": "#292e42",
   "border": "#2f3549",
   "text": "#c0caf5",
   "muted": "#9aa5ce",
   "accent": "#7aa2f7",
   "on_accent": "#16161e",
   "dark": true
  },
  "One Dark": {
   "bg": "#21252b",
   "surface": "#282c34",
   "surface2": "#2c313a",
   "elevated": "#333842",
   "border": "#3e4451",
   "text": "#d7dae0",
   "muted": "#9da5b4",
   "accent": "#61afef",
   "on_accent": "#1b1e24",
   "dark": true
  },
  "Rosé Pine": {
   "bg": "#191724",
   "surface": "#1f1d2e",
   "surface2": "#26233a",
   "elevated": "#2a273f",
   "border": "#403d52",
   "text": "#e0def4",
   "muted": "#908caa",
   "accent": "#ebbcba",
   "on_accent": "#191724",
   "dark": true
  },
  "Everforest": {
   "bg": "#272e33",
   "surface": "#2d353b",
   "surface2": "#343f44",
   "elevated": "#3d484d",
   "border": "#475258",
   "text": "#d3c6aa",
   "muted": "#9da9a0",
   "accent": "#a7c080",
   "on_accent": "#272e33",
   "dark": true
  }
 },
 "families": {
  "Grafite": "ReproDoctor",
  "Meia-noite": "ReproDoctor",
  "Marfim": "ReproDoctor",
  "Sépia": "ReproDoctor",
  "OLED": "ReproDoctor",
  "Floresta": "ReproDoctor",
  "Dracula": "Públicos",
  "Nord": "Públicos",
  "Gruvbox": "Públicos",
  "Solarized Escuro": "Públicos",
  "Solarized Claro": "Públicos",
  "Catppuccin Mocha": "Públicos",
  "Catppuccin Latte": "Públicos",
  "Tokyo Night": "Públicos",
  "One Dark": "Públicos",
  "Rosé Pine": "Públicos",
  "Everforest": "Públicos"
 },
 "credits": {
  "Dracula": "Zeno Rocha · draculatheme.com · MIT",
  "Nord": "Arctic Ice Studio & Sven Greb · nordtheme.com · MIT",
  "Gruvbox": "Pavel Pertsev (morhetz) · github.com/morhetz/gruvbox · MIT",
  "Solarized Escuro": "Ethan Schoonover · ethanschoonover.com/solarized · MIT",
  "Solarized Claro": "Ethan Schoonover · ethanschoonover.com/solarized · MIT",
  "Catppuccin Mocha": "Catppuccin · catppuccin.com · MIT",
  "Catppuccin Latte": "Catppuccin · catppuccin.com · MIT",
  "Tokyo Night": "enkia · github.com/enkia/tokyo-night-vscode-theme · MIT",
  "One Dark": "Atom (GitHub) · github.com/atom/one-dark-syntax · MIT",
  "Rosé Pine": "Rosé Pine · rosepinetheme.com · MIT",
  "Everforest": "sainnhe · github.com/sainnhe/everforest · MIT"
 },
 "dicionario": {
  "protocolo": "dicionario-atomico/0.4",
  "perfil": "Vivo + M-SUC",
  "modulos": [
   "M-PAG/0.4",
   "M-CAT/0.4",
   "M-IDX/0.4",
   "M-HIS/0.4",
   "M-COD/0.4",
   "M-SUC/0.4"
  ],
  "cobertura": 1.0,
  "inventario": 168,
  "secoes": [
   [
    "cabecalho",
    "Nome, ID e categoria"
   ],
   [
    "resumo",
    "Resumo"
   ],
   [
    "sintaxe",
    "Sintaxe / assinatura"
   ],
   [
    "descricao",
    "Descrição detalhada"
   ],
   [
    "parametros",
    "Argumentos, parâmetros e retorno"
   ],
   [
    "estados",
    "Estados, eventos e comportamentos relacionados"
   ],
   [
    "exemplos",
    "Exemplos de uso"
   ],
   [
    "detalhes",
    "Detalhes e observações"
   ],
   [
    "alvo",
    "Localização no código"
   ],
   [
    "ver_tambem",
    "Ver também"
   ],
   [
    "historico",
    "Histórico de versões da entrada"
   ]
  ],
  "entradas": [
   {
    "id": "niymekxvbs",
    "nome": "Segunda cor (degradê)",
    "resumo": "Pinta o botão play e a barra de progresso com um degradê entre as duas cores.",
    "alvo": "comando#accent2",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "accent2 [#rrggbb|reset]",
     "parametros": "Argumentos: [#rrggbb|reset]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[rgomtzy6cm|accent2]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "n5r2dsm3gc",
    "nome": "Restaurar aparência",
    "resumo": "Volta todas as chaves de aparência avançada ao padrão de fábrica (mantém o tema).",
    "alvo": "comando#appearance-reset",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "appearance-reset"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ki34pjg2sj",
    "nome": "Fundo do palco",
    "resumo": "cover = capa desfocada; gradient = brilho da cor; image = papel de parede; none = liso.",
    "alvo": "comando#backdrop",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "backdrop <cover|gradient|image|none>",
     "parametros": "Argumentos: <cover|gradient|image|none>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[r25m7pshgk|backdrop]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "zm5qa3wiko",
    "nome": "Desfoque do fundo",
    "resumo": "Quanto desfocar a capa ou o papel de parede no fundo do palco (0 = nítido).",
    "alvo": "comando#backdrop-blur",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "backdrop-blur <0-100>",
     "parametros": "Argumentos: <0-100>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[avmryhqnvt|backdrop_blur]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "453j2lio4t",
    "nome": "Opacidade do fundo",
    "resumo": "Opacidade da imagem de fundo do palco (0 = invisível, 1 = plena).",
    "alvo": "comando#backdrop-opacity",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "backdrop-opacity <0-1>",
     "parametros": "Argumentos: <0-1>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[mwgtw6ymcg|backdrop_opacity]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mzrydnldul",
    "nome": "Tamanho máximo da capa",
    "resumo": "Lado máximo da capa no palco, em pixels.",
    "alvo": "comando#cover-size",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "cover-size <px>",
     "parametros": "Argumentos: <px>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[mct7ablgxy|cover_max]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7fmghrywgj",
    "nome": "Densidade",
    "resumo": "Espaçamento das listas e botões: compact, normal ou comfortable.",
    "alvo": "comando#density",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "density <compact|normal|comfortable>",
     "parametros": "Argumentos: <compact|normal|comfortable>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[nj4xzprv4d|density]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "pwwa6vq5gu",
    "nome": "Brilho da cor no palco",
    "resumo": "Intensidade do brilho da cor de destaque no palco (0 desliga).",
    "alvo": "comando#glow",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "glow <0-120>",
     "parametros": "Argumentos: <0-120>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[7povztdkxm|glow]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "lso2gaqf7s",
    "nome": "Traço dos ícones",
    "resumo": "Espessura do traço dos ícones vetoriais (1,0 fino … 3,0 grosso).",
    "alvo": "comando#icon-stroke",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "icon-stroke <1.0-3.0>",
     "parametros": "Argumentos: <1.0-3.0>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[xew47m56gj|icon_stroke]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "pmfxptlxh7",
    "nome": "Transparência da janela",
    "resumo": "Transparência da janela inteira (0,3 a 1).",
    "alvo": "comando#opacity",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "opacity <0.3-1>",
     "parametros": "Argumentos: <0.3-1>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[5po4eni7vk|window_opacity]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fsjd3prdeo",
    "nome": "Arredondamento",
    "resumo": "Arredondamento dos cantos em px, para qualquer tema; reset volta ao do tema.",
    "alvo": "comando#radius",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "radius <0-28|reset>",
     "parametros": "Argumentos: <0-28|reset>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[2hxfe7x5i6|radius]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "exdnllc5cj",
    "nome": "Importar tema público",
    "resumo": "Converte temas do VS Code (.json), base16/base24 (.yaml) e Windows Terminal (.json) em temas ReproDoctor.",
    "alvo": "comando#theme-import",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "theme-import [arquivo]",
     "parametros": "Argumentos: [arquivo]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tp6vu6rex7",
    "nome": "Escala dos títulos",
    "resumo": "Tamanho dos títulos em serifa, relativo ao padrão.",
    "alvo": "comando#title-scale",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "title-scale <0.6-2>",
     "parametros": "Argumentos: <0.6-2>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[tz5r73akvu|title_scale]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ypajbij2zi",
    "nome": "Papel de parede",
    "resumo": "Define a imagem de fundo do palco e liga o modo image.",
    "alvo": "comando#wallpaper",
    "categoria": "Comandos · Aparência",
    "secoes": {
     "sintaxe": "wallpaper [imagem|none]",
     "parametros": "Argumentos: [imagem|none]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[jed3me32fu|backdrop_image]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "eszdxzx52f",
    "nome": "Copiar caminho",
    "resumo": "Copia o caminho do arquivo atual para a área de transferência.",
    "alvo": "comando#copy-path",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "copy-path"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "hfusgyumdt",
    "nome": "Copiar tempo atual",
    "resumo": "Copia o tempo atual (mm:ss) para a área de transferência.",
    "alvo": "comando#copy-timestamp",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "copy-timestamp",
     "exemplos": "Ctrl+Shift+C  →  copy-timestamp"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "cghgnbgy3z",
    "nome": "Adicionar à fila",
    "resumo": "Adiciona caminhos ao fim da fila sem interromper o que está tocando.",
    "alvo": "comando#enqueue",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "enqueue <caminho> [...]",
     "parametros": "Argumentos: <caminho> [...]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "z7m7v2lkff",
    "nome": "Abrir caminhos",
    "resumo": "Adiciona caminhos (arquivos, pastas, playlists ou URLs) e toca o primeiro.",
    "alvo": "comando#open",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "open <caminho> [...]",
     "parametros": "Argumentos: <caminho> [...]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "42giitj45m",
    "nome": "Abrir arquivos…",
    "resumo": "Abre o seletor de arquivos e toca o primeiro escolhido.",
    "alvo": "comando#open-files",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "open-files",
     "exemplos": "Ctrl+O  →  open-files"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "vex3bhixvr",
    "nome": "Abrir pasta…",
    "resumo": "Abre uma pasta inteira (com subpastas) em ordem natural.",
    "alvo": "comando#open-folder",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "open-folder",
     "exemplos": "Ctrl+Shift+O  →  open-folder"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "wait6pf3tt",
    "nome": "Abrir URL…",
    "resumo": "Abre um endereço http/https/rtsp/mms; sem argumento, pergunta.",
    "alvo": "comando#open-url",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "open-url [url]",
     "parametros": "Argumentos: [url]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+U  →  open-url"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "kurz22t56f",
    "nome": "Mostrar na pasta",
    "resumo": "Abre o Explorer com o arquivo atual selecionado.",
    "alvo": "comando#reveal-in-folder",
    "categoria": "Comandos · Arquivos",
    "secoes": {
     "sintaxe": "reveal-in-folder",
     "exemplos": "Ctrl+E  →  reveal-in-folder"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "kraqbf7ozf",
    "nome": "Ir para capítulo",
    "resumo": "Salta para o capítulo de número n (começa em 1).",
    "alvo": "comando#chapter",
    "categoria": "Comandos · Capítulos",
    "secoes": {
     "sintaxe": "chapter <n>",
     "parametros": "Argumentos: <n>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "f4g2yqekn7",
    "nome": "Próximo capítulo",
    "resumo": "Pula para o início do próximo capítulo.",
    "alvo": "comando#chapter-next",
    "categoria": "Comandos · Capítulos",
    "secoes": {
     "sintaxe": "chapter-next",
     "exemplos": "Ctrl+Right  →  chapter-next\nPgDown  →  chapter-next"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4r7pq2mrjb",
    "nome": "Capítulo anterior",
    "resumo": "Volta ao início do capítulo; se já estiver no começo, vai ao anterior.",
    "alvo": "comando#chapter-prev",
    "categoria": "Comandos · Capítulos",
    "secoes": {
     "sintaxe": "chapter-prev",
     "exemplos": "Ctrl+Left  →  chapter-prev\nPgUp  →  chapter-prev"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fvzj6qizxm",
    "nome": "Limpar fila",
    "resumo": "Esvazia a fila e para a reprodução.",
    "alvo": "comando#playlist-clear",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "playlist-clear",
     "exemplos": "Ctrl+Shift+Del  →  playlist-clear"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ozxukak6gr",
    "nome": "Carregar playlist…",
    "resumo": "Carrega M3U, M3U8 ou PLS e começa a tocar.",
    "alvo": "comando#playlist-load",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "playlist-load [arquivo]",
     "parametros": "Argumentos: [arquivo]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+L  →  playlist-load"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "e37cycolhy",
    "nome": "Remover selecionados",
    "resumo": "Remove os itens selecionados na fila.",
    "alvo": "comando#playlist-remove",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "playlist-remove",
     "exemplos": "Del  →  playlist-remove"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "f53x5u3fmk",
    "nome": "Salvar playlist…",
    "resumo": "Salva a fila em M3U8 (pergunta o arquivo se não informado).",
    "alvo": "comando#playlist-save",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "playlist-save [arquivo]",
     "parametros": "Argumentos: [arquivo]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+S  →  playlist-save"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "idooo3nddi",
    "nome": "Ordenar fila",
    "resumo": "Ordena a fila: natural (Cap 2 antes de Cap 10), name, path, reverse ou random.",
    "alvo": "comando#playlist-sort",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "playlist-sort [natural|name|path|reverse|random]",
     "parametros": "Argumentos: [natural|name|path|reverse|random]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "me6l27iu2k",
    "nome": "Repetir",
    "resumo": "off = sem repetição · all = toda a fila · one = faixa atual · cycle = alterna.",
    "alvo": "comando#repeat",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "repeat [off|all|one|cycle]",
     "parametros": "Argumentos: [off|all|one|cycle]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "R  →  repeat cycle",
     "ver_tambem": "[[7ocov5hds4|repeat]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "lvtwflbcoi",
    "nome": "Aleatório",
    "resumo": "Liga/desliga a ordem aleatória; aceita on ou off explicitamente.",
    "alvo": "comando#shuffle",
    "categoria": "Comandos · Fila",
    "secoes": {
     "sintaxe": "shuffle [on|off]",
     "parametros": "Argumentos: [on|off]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Shift+R  →  shuffle",
     "ver_tambem": "[[5pbwmhe4lo|shuffle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "r5kmaqcpko",
    "nome": "Sobre",
    "resumo": "Versão, motor em uso, contagem de comandos, atalhos e temas.",
    "alvo": "comando#about",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "about"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "kg2ffnjyhr",
    "nome": "Cor de destaque",
    "resumo": "Troca a cor de destaque de qualquer tema; reset volta à cor do tema.",
    "alvo": "comando#accent",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "accent <#rrggbb|reset>",
     "parametros": "Argumentos: <#rrggbb|reset>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[toadvown7o|accent]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "cjyaivvhgi",
    "nome": "Dicionário",
    "resumo": "Sem argumento, abre o Dicionário do ReproDoctor. Com um termo (comando, chave de configuração, tema ou nome), mostra o resumo da entrada na tela, como uma glosa.",
    "alvo": "comando#dictionary",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "dictionary [comando|chave|tema|nome]",
     "parametros": "Argumentos: [comando|chave|tema|nome]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Shift+F1  →  dictionary"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "jbjtuhk4rp",
    "nome": "Abrir documentação",
    "resumo": "Documentar é viver: abre o guia pedido (local ou no GitHub).",
    "alvo": "comando#docs",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "docs [index|manual|comandos|dicionario|protocolo|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]",
     "parametros": "Argumentos: [index|manual|comandos|dicionario|protocolo|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tvgrwqtq2h",
    "nome": "Tela cheia",
    "resumo": "Alterna a tela cheia; os controles somem quando o mouse para sobre um vídeo.",
    "alvo": "comando#fullscreen",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "fullscreen",
     "exemplos": "F  →  fullscreen\nF11  →  fullscreen"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "64b5rt7n3u",
    "nome": "Sair da tela cheia / mini",
    "resumo": "Sai da tela cheia ou do modo mini e devolve o teclado aos atalhos.",
    "alvo": "comando#fullscreen-exit",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "fullscreen-exit",
     "exemplos": "Esc  →  fullscreen-exit"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4ritsv6aq7",
    "nome": "Atalhos de teclado",
    "resumo": "Lista todos os atalhos do seu keymap, agrupados por categoria.",
    "alvo": "comando#help-keys",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "help-keys",
     "exemplos": "F1  →  help-keys"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "djsrl5wv2p",
    "nome": "Informações da mídia",
    "resumo": "Mostra título, posição, velocidade e motor no OSD.",
    "alvo": "comando#info",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "info",
     "exemplos": "I  →  info"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "u3q7ri4rvn",
    "nome": "Editor de atalhos…",
    "resumo": "Abre o editor visual de atalhos, com gravação de teclas e detecção de conflitos.",
    "alvo": "comando#keymap-editor",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "keymap-editor",
     "exemplos": "Ctrl+Shift+K  →  keymap-editor"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "2m7aarreyy",
    "nome": "Barra de menus",
    "resumo": "Mostra ou esconde a barra de menus.",
    "alvo": "comando#menubar-toggle",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "menubar-toggle",
     "exemplos": "F10  →  menubar-toggle",
     "ver_tambem": "[[c3eskafcar|show_menubar]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "24kltldivm",
    "nome": "Modo mini",
    "resumo": "Modo mini: só a barra de controles, numa janela estreita.",
    "alvo": "comando#mini-toggle",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "mini-toggle",
     "exemplos": "F8  →  mini-toggle"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "6rjd6gbh7t",
    "nome": "Sempre no topo",
    "resumo": "Mantém a janela acima das outras.",
    "alvo": "comando#on-top-toggle",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "on-top-toggle",
     "exemplos": "Ctrl+Shift+T  →  on-top-toggle",
     "ver_tambem": "[[g353jol44w|always_on_top]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "dygt7jwtr3",
    "nome": "Mostrar mensagem",
    "resumo": "Mostra uma mensagem flutuante — útil para dar retorno em macros.",
    "alvo": "comando#osd",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "osd <texto>",
     "parametros": "Argumentos: <texto>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[gvarqfxryt|osd]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ykb2nlkk4a",
    "nome": "Paleta de comandos",
    "resumo": "Abre a paleta de comandos: busque por nome ou digite um comando com argumentos.",
    "alvo": "comando#palette",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "palette",
     "exemplos": "Ctrl+K  →  palette\nCtrl+Shift+P  →  palette"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "lzugzc4nam",
    "nome": "Preferências…",
    "resumo": "Abre as preferências (reprodução, timer, aparência, sistema).",
    "alvo": "comando#preferences",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "preferences",
     "exemplos": "Ctrl+,  →  preferences"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "psebyherap",
    "nome": "Barra lateral",
    "resumo": "Mostra ou esconde a barra lateral (Fila, Capítulos, Marcadores).",
    "alvo": "comando#sidebar-toggle",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "sidebar-toggle",
     "exemplos": "F9  →  sidebar-toggle",
     "ver_tambem": "[[ezxk6aw4sk|sidebar_visible]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "eodwdplufx",
    "nome": "Tema",
    "resumo": "Aplica um tema pelo nome (embutido, público ou seu). Use aspas se houver espaço.",
    "alvo": "comando#theme",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "theme <nome>",
     "parametros": "Argumentos: <nome>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[rvqnfo7mhb|theme]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ckfb3kqvam",
    "nome": "Próximo tema",
    "resumo": "Passa para o próximo tema da lista.",
    "alvo": "comando#theme-cycle",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "theme-cycle",
     "exemplos": "Ctrl+Alt+T  →  theme-cycle",
     "ver_tambem": "[[rvqnfo7mhb|theme]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "t4mzg7d3av",
    "nome": "Escala da interface",
    "resumo": "Escala as fontes da interface: +0.1, -0.1 ou um valor absoluto (0,7 a 2).",
    "alvo": "comando#ui-zoom",
    "categoria": "Comandos · Interface",
    "secoes": {
     "sintaxe": "ui-zoom <±delta|valor>",
     "parametros": "Argumentos: <±delta|valor>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+=  →  ui-zoom +0.1\nCtrl+-  →  ui-zoom -0.1\nCtrl+0  →  ui-zoom 1",
     "ver_tambem": "[[fhyxyjenxt|ui_scale]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "pmgkn5izsj",
    "nome": "Repetição A-B",
    "resumo": "1º uso marca A, 2º marca B, 3º desliga.",
    "alvo": "comando#ab-loop",
    "categoria": "Comandos · Marcadores",
    "secoes": {
     "sintaxe": "ab-loop",
     "exemplos": "Shift+L  →  ab-loop"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "2mioa4imlq",
    "nome": "Adicionar marcador",
    "resumo": "Marca a posição atual; sem rótulo, pergunta (sugere o nome do capítulo).",
    "alvo": "comando#bookmark-add",
    "categoria": "Comandos · Marcadores",
    "secoes": {
     "sintaxe": "bookmark-add [rótulo]",
     "parametros": "Argumentos: [rótulo]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "B  →  bookmark-add"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "nabo4nrebo",
    "nome": "Próximo marcador",
    "resumo": "Salta para o próximo marcador deste arquivo (volta ao primeiro no fim).",
    "alvo": "comando#bookmark-next",
    "categoria": "Comandos · Marcadores",
    "secoes": {
     "sintaxe": "bookmark-next",
     "exemplos": "Shift+B  →  bookmark-next"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "uyygbrw3sh",
    "nome": "Marcador anterior",
    "resumo": "Salta para o marcador anterior deste arquivo.",
    "alvo": "comando#bookmark-prev",
    "categoria": "Comandos · Marcadores",
    "secoes": {
     "sintaxe": "bookmark-prev",
     "exemplos": "Alt+B  →  bookmark-prev"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "icpl7ld3k5",
    "nome": "Ir para o tempo…",
    "resumo": "Pergunta um tempo (hh:mm:ss, mm:ss, segundos ou %) e salta para ele.",
    "alvo": "comando#goto-time",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "goto-time",
     "exemplos": "Ctrl+G  →  goto-time"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tktk55optk",
    "nome": "Próxima faixa",
    "resumo": "Vai para o próximo item da fila (respeita aleatório e repetir).",
    "alvo": "comando#next",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "next",
     "exemplos": "Media Next  →  next\nN  →  next"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "s3shyij56t",
    "nome": "Pausar",
    "resumo": "Pausa sem perder a posição.",
    "alvo": "comando#pause",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "pause"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "vnmk2cydiq",
    "nome": "Reproduzir",
    "resumo": "Toca (ou retoma) a mídia atual.",
    "alvo": "comando#play",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "play"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "e7wulkmabz",
    "nome": "Tocar item da fila",
    "resumo": "Toca o n-ésimo item da fila (começa em 1).",
    "alvo": "comando#play-index",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "play-index <n>",
     "parametros": "Argumentos: <n>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "dfxtswsoqz",
    "nome": "Reproduzir / pausar",
    "resumo": "Alterna entre tocar e pausar. Sem nada carregado, abre o seletor de arquivos.",
    "alvo": "comando#play-pause",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "play-pause",
     "exemplos": "Space  →  play-pause\nK  →  play-pause\nToggle Media Play/Pause  →  play-pause\nMedia Play  →  play-pause"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "lck2mt6nig",
    "nome": "Faixa anterior",
    "resumo": "Volta ao início da faixa; se já estiver nos primeiros 5 s, vai para a anterior.",
    "alvo": "comando#prev",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "prev",
     "exemplos": "Media Previous  →  prev\nP  →  prev"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "btdee5lckz",
    "nome": "Saltar (relativo)",
    "resumo": "Salta N segundos para frente (+) ou para trás (-). Aceita mm:ss.",
    "alvo": "comando#seek",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "seek <±segundos>",
     "parametros": "Argumentos: <±segundos>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "J  →  seek -10\nL  →  seek +10\nShift+Left  →  seek -5\nShift+Right  →  seek +5\nAlt+Left  →  seek -60\nAlt+Right  →  seek +60",
     "ver_tambem": "[[mgfekwhqut|skip_small]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ftal5g5lyd",
    "nome": "Ir para posição",
    "resumo": "Posição absoluta: 90, 1:30, 1:02:03 ou 50%.",
    "alvo": "comando#seek-to",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "seek-to <tempo|%>",
     "parametros": "Argumentos: <tempo|%>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+R  →  seek-to 0\nHome  →  seek-to 0\n1  →  seek-to 10%\n2  →  seek-to 20%\n3  →  seek-to 30%\n4  →  seek-to 40%\n5  →  seek-to 50%\n6  →  seek-to 60%\n7  →  seek-to 70%\n8  →  seek-to 80%\n9  →  seek-to 90%"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ltwqriov5k",
    "nome": "Voltar (preferência)",
    "resumo": "Volta o número de segundos definido em skip_back (padrão 10).",
    "alvo": "comando#skip-back",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "skip-back",
     "exemplos": "Left  →  skip-back",
     "ver_tambem": "[[7vnit5lwo5|skip_back]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7wrfni2mgc",
    "nome": "Avançar (preferência)",
    "resumo": "Avança o número de segundos definido em skip_forward (padrão 30).",
    "alvo": "comando#skip-forward",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "skip-forward",
     "exemplos": "Right  →  skip-forward",
     "ver_tambem": "[[tvc5q6w72b|skip_forward]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "gxyosytah3",
    "nome": "Parar",
    "resumo": "Para e volta ao início, guardando a posição para retomar depois.",
    "alvo": "comando#stop",
    "categoria": "Comandos · Reprodução",
    "secoes": {
     "sintaxe": "stop",
     "exemplos": "Media Stop  →  stop\nS  →  stop"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ftrrafixk7",
    "nome": "Criar atalho",
    "resumo": "Ex.: bind F12 \"speed 1; osd Normal\". Grava no keymap.conf.",
    "alvo": "comando#bind",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "bind <tecla> <comando...>",
     "parametros": "Argumentos: <tecla> <comando...>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[mgfekwhqut|skip_small]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "huale5qgjx",
    "nome": "Abrir configuração",
    "resumo": "Abre a pasta do usuário ou um dos arquivos de configuração no editor.",
    "alvo": "comando#config-open",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "config-open [folder|keymap|qss|settings|themes|plugins]",
     "parametros": "Argumentos: [folder|keymap|qss|settings|themes|plugins]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "dwimjxzge6",
    "nome": "Recarregar configuração",
    "resumo": "Relê keymap.conf, temas, user.qss e plugins.",
    "alvo": "comando#config-reload",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "config-reload",
     "exemplos": "F5  →  config-reload",
     "ver_tambem": "[[sdebeliv3t|plugins_enabled]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tanrrthqcb",
    "nome": "Sair",
    "resumo": "Salva tudo e fecha o programa (mesmo com 'fechar para a bandeja' ligado).",
    "alvo": "comando#quit",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "quit",
     "exemplos": "Ctrl+Q  →  quit"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7u7efwopae",
    "nome": "Alterar preferência",
    "resumo": "Edita qualquer chave do settings.json. Ex.: set skip_back 15",
    "alvo": "comando#set",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "set <chave> <valor-json>",
     "parametros": "Argumentos: <chave> <valor-json>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "zk7clkqm5j",
    "nome": "Exportar tema",
    "resumo": "Grava o tema atual como .json editável na pasta de temas.",
    "alvo": "comando#theme-export",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "theme-export [nome]",
     "parametros": "Argumentos: [nome]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "diul3rgbiv",
    "nome": "Alternar preferência",
    "resumo": "Inverte uma preferência booleana. Ex.: toggle osd",
    "alvo": "comando#toggle",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "toggle <chave>",
     "parametros": "Argumentos: <chave>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "iqv4gs2wao",
    "nome": "Remover atalho",
    "resumo": "Remove uma tecla do keymap.conf e recarrega os atalhos.",
    "alvo": "comando#unbind",
    "categoria": "Comandos · Sistema",
    "secoes": {
     "sintaxe": "unbind <tecla>",
     "parametros": "Argumentos: <tecla>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4iyzyrzkon",
    "nome": "Timer: minutos",
    "resumo": "Pausa depois de N minutos de reprodução (aceita frações: sleep 0.5 = 30 s).",
    "alvo": "comando#sleep",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep <minutos>",
     "parametros": "Argumentos: <minutos>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+T, 1  →  sleep 15\nCtrl+T, 3  →  sleep 30\nCtrl+T, 4  →  sleep 45\nCtrl+T, 6  →  sleep 60\nCtrl+T, 9  →  sleep 90",
     "ver_tambem": "[[mrgihiuhvb|sleep_presets]], [[paxukzbw6c|sleep_last_minutes]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "3ofdviehwn",
    "nome": "Timer: às hh:mm",
    "resumo": "Pausa num horário do relógio (conta mesmo pausado).",
    "alvo": "comando#sleep-at",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-at <hh:mm>",
     "parametros": "Argumentos: <hh:mm>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "yjcif4lv2l",
    "nome": "Timer: personalizado…",
    "resumo": "Pergunta a quantidade de minutos.",
    "alvo": "comando#sleep-dialog",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-dialog"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mi675afx4l",
    "nome": "Timer: fim do capítulo",
    "resumo": "Pausa ao fim do capítulo atual (precisa de capítulos).",
    "alvo": "comando#sleep-end-chapter",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-end-chapter",
     "exemplos": "Ctrl+T, C  →  sleep-end-chapter"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "xrfx26ce6v",
    "nome": "Timer: fim da faixa",
    "resumo": "Pausa quando a faixa atual terminar, sem avançar a fila.",
    "alvo": "comando#sleep-end-track",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-end-track",
     "exemplos": "Ctrl+T, F  →  sleep-end-track"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fexcr326b7",
    "nome": "Timer: estender",
    "resumo": "Acrescenta minutos ao timer (padrão 5); se desligado, liga com esse tempo.",
    "alvo": "comando#sleep-extend",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-extend [minutos]",
     "parametros": "Argumentos: [minutos]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Shift+T  →  sleep-extend 5"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "uy4lfy6jsy",
    "nome": "Timer: desligar",
    "resumo": "Desliga o timer e restaura o volume, se estava em fade.",
    "alvo": "comando#sleep-off",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-off",
     "exemplos": "Ctrl+T, 0  →  sleep-off"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "5enweidw6z",
    "nome": "Timer: ligar/desligar",
    "resumo": "Liga com a última duração usada, ou desliga.",
    "alvo": "comando#sleep-toggle",
    "categoria": "Comandos · Timer",
    "secoes": {
     "sintaxe": "sleep-toggle",
     "exemplos": "T  →  sleep-toggle",
     "ver_tambem": "[[paxukzbw6c|sleep_last_minutes]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "shr5uvcmdd",
    "nome": "Definir velocidade",
    "resumo": "De 0,25× a 4×. O padrão de fábrica é 1× (ajuste em default_speed).",
    "alvo": "comando#speed",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed <valor>",
     "parametros": "Argumentos: <valor>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Alt+1  →  speed 0.5\nAlt+2  →  speed 0.75\nAlt+3  →  speed 1\nAlt+4  →  speed 1.25\nAlt+5  →  speed 1.5\nAlt+6  →  speed 2\nCtrl+Alt+N  →  speed 0.75; volume 50; sleep 20; osd \"Modo noite\"\nCtrl+Alt+F  →  speed 1.5; osd \"Modo foco\""
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "e5fivtekxn",
    "nome": "Somar à velocidade",
    "resumo": "Soma (ou subtrai) um valor à velocidade atual. Ex.: speed-add -0.1",
    "alvo": "comando#speed-add",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-add <±delta>",
     "parametros": "Argumentos: <±delta>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fn64zorifc",
    "nome": "Alternar entre velocidades",
    "resumo": "Avança para o próximo valor da lista; sem lista, usa speed_presets.",
    "alvo": "comando#speed-cycle",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-cycle <v1> <v2> [...]",
     "parametros": "Argumentos: <v1> <v2> [...]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+Shift+S  →  speed-cycle 0.5 0.75 1 1.5 2",
     "ver_tambem": "[[z23wmeia5v|speed_presets]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "bsvc3tql2z",
    "nome": "Velocidade personalizada…",
    "resumo": "Abre uma caixa para digitar a velocidade exata.",
    "alvo": "comando#speed-dialog",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-dialog"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "q57d5oxkqj",
    "nome": "Multiplicar velocidade",
    "resumo": "Multiplica a velocidade. Ex.: speed-mul 2 dobra; speed-mul 0.5 reduz à metade.",
    "alvo": "comando#speed-mul",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-mul <fator>",
     "parametros": "Argumentos: <fator>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "{  →  speed-mul 0.5\n}  →  speed-mul 2"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "dax7n5ag7u",
    "nome": "Velocidade padrão",
    "resumo": "Volta à velocidade padrão (default_speed, 1× de fábrica).",
    "alvo": "comando#speed-reset",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-reset",
     "exemplos": "Backspace  →  speed-reset",
     "ver_tambem": "[[cjotdbgdqa|default_speed]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ijiy5r5evq",
    "nome": "Passo de velocidade",
    "resumo": "Anda n passos de speed_step (padrão 0,05). Ex.: speed-step +2",
    "alvo": "comando#speed-step",
    "categoria": "Comandos · Velocidade",
    "secoes": {
     "sintaxe": "speed-step [±n]",
     "parametros": "Argumentos: [±n]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "[  →  speed-step -1\n]  →  speed-step +1",
     "ver_tambem": "[[2hxlaoqb6v|speed_step]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ugtyo5yw6x",
    "nome": "Mudo",
    "resumo": "Liga ou desliga o mudo, preservando o volume.",
    "alvo": "comando#mute",
    "categoria": "Comandos · Volume",
    "secoes": {
     "sintaxe": "mute",
     "exemplos": "M  →  mute",
     "ver_tambem": "[[b6oqccsd3d|muted]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "xeuonzrwii",
    "nome": "Definir volume",
    "resumo": "Define o volume absoluto. Até 200% com o motor VLC; até 100% no Media Foundation.",
    "alvo": "comando#volume",
    "categoria": "Comandos · Volume",
    "secoes": {
     "sintaxe": "volume <0-200>",
     "parametros": "Argumentos: <0-200>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "ver_tambem": "[[oul5yljo6n|volume]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "j4q3wbwn2t",
    "nome": "Somar ao volume",
    "resumo": "Soma (ou subtrai) pontos percentuais ao volume.",
    "alvo": "comando#volume-add",
    "categoria": "Comandos · Volume",
    "secoes": {
     "sintaxe": "volume-add <±n>",
     "parametros": "Argumentos: <±n>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fdy3xadb5h",
    "nome": "Passo de volume",
    "resumo": "Anda n passos de volume_step (padrão 5%).",
    "alvo": "comando#volume-step",
    "categoria": "Comandos · Volume",
    "secoes": {
     "sintaxe": "volume-step [±n]",
     "parametros": "Argumentos: [±n]. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Up  →  volume-step +1\nDown  →  volume-step -1",
     "ver_tambem": "[[swoisvqhwe|volume_step]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4znf7hpoyb",
    "nome": "Proporção da imagem",
    "resumo": "Força uma proporção de imagem; reset volta à automática (motor VLC).",
    "alvo": "comando#aspect",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "aspect <16:9|4:3|...|reset>",
     "parametros": "Argumentos: <16:9|4:3|...|reset>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "dk7f4zxsoe",
    "nome": "Alternar proporção",
    "resumo": "Alterna entre as proporções comuns (motor VLC).",
    "alvo": "comando#aspect-cycle",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "aspect-cycle",
     "exemplos": "A  →  aspect-cycle"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ymjuiop2wk",
    "nome": "Próxima faixa de áudio",
    "resumo": "Passa para a próxima faixa de áudio — útil em filmes dublados (motor VLC).",
    "alvo": "comando#audio-cycle",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "audio-cycle",
     "exemplos": "Shift+A  →  audio-cycle"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mjh4pouwjz",
    "nome": "Atraso do áudio",
    "resumo": "Atrasa (+) ou adianta (−) o áudio em milissegundos (motor VLC).",
    "alvo": "comando#audio-delay",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "audio-delay <±ms>",
     "parametros": "Argumentos: <±ms>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Ctrl+Z  →  audio-delay -50\nCtrl+X  →  audio-delay +50"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "hrj5k45clx",
    "nome": "Equalizador",
    "resumo": "Aplica um preset do equalizador pelo número, ou off (motor VLC).",
    "alvo": "comando#equalizer",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "equalizer <n|off>",
     "parametros": "Argumentos: <n|off>. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "46eeccrbp7",
    "nome": "Capturar imagem",
    "resumo": "Salva o quadro atual do vídeo em PNG na pasta Imagens.",
    "alvo": "comando#snapshot",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "snapshot",
     "exemplos": "Ctrl+P  →  snapshot"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "6acdvl2ebp",
    "nome": "Próxima legenda",
    "resumo": "Passa para a próxima legenda (motor VLC).",
    "alvo": "comando#sub-cycle",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "sub-cycle",
     "exemplos": "V  →  sub-cycle"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "56oal65pni",
    "nome": "Atraso da legenda",
    "resumo": "Atrasa (+) ou adianta (−) a legenda em milissegundos (motor VLC).",
    "alvo": "comando#sub-delay",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "sub-delay <±ms>",
     "parametros": "Argumentos: <±ms>. Entre <> é obrigatório; entre [] é opcional; | separa as opções.",
     "exemplos": "Z  →  sub-delay -100\nX  →  sub-delay +100"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "eni5xghbij",
    "nome": "Carregar legenda…",
    "resumo": "Carrega uma legenda externa (.srt, .ass, .vtt…). Arrastar o arquivo também funciona.",
    "alvo": "comando#sub-load",
    "categoria": "Comandos · Vídeo",
    "secoes": {
     "sintaxe": "sub-load [arquivo]",
     "parametros": "Argumentos: [arquivo]. Entre <> é obrigatório; entre [] é opcional; | separa as opções."
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ets3n3dgoo",
    "nome": "Motor de reprodução",
    "resumo": "Escolhe quem toca a mídia: o libVLC, que abre praticamente qualquer formato, ou o Qt Multimedia com o Media Foundation do Windows. Em auto, usa o VLC quando ele está instalado.",
    "alvo": "config#engine",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set engine <valor-json>",
     "parametros": "auto | vlc | qt. Vale a partir da próxima abertura do programa. Padrão: \"auto\".",
     "exemplos": "set engine \"auto\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "cjotdbgdqa",
    "nome": "Velocidade padrão",
    "resumo": "Velocidade com que toda mídia começa e para onde [[dax7n5ag7u|speed-reset]] volta. É 1× desde a versão 2.1; nas versões 1.0 e 2.0 era 0,5×.",
    "alvo": "config#default_speed",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set default_speed <valor-json>",
     "parametros": "Número de 0.1 a 4.0. Padrão: 1.0.",
     "exemplos": "set default_speed 1.0",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "2hxlaoqb6v",
    "nome": "Passo de velocidade",
    "resumo": "Quanto a velocidade sobe ou desce a cada [[ijiy5r5evq|speed-step]], como nas teclas ] e [.",
    "alvo": "config#speed_step",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set speed_step <valor-json>",
     "parametros": "Número positivo; padrão 0.05. Padrão: 0.05.",
     "exemplos": "set speed_step 0.05",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "z23wmeia5v",
    "nome": "Velocidades prontas",
    "resumo": "Lista de velocidades oferecidas no menu Velocidade e percorridas por [[fn64zorifc|speed-cycle]] quando ele é chamado sem argumentos.",
    "alvo": "config#speed_presets",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set speed_presets <valor-json>",
     "parametros": "Lista de números, por exemplo [0.75, 1, 1.5, 2]. Padrão: [0.5,0.75,1.0,1.25,1.5,1.75,2.0,2.5,3.0].",
     "exemplos": "set speed_presets [0.5,0.75,1.0,1.25,1.5,1.75,2.0,2.5,3.0]",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "yccaeecnj6",
    "nome": "Lembrar velocidade por arquivo",
    "resumo": "Quando ligada, cada arquivo volta a tocar na última velocidade usada nele, em vez da [[cjotdbgdqa|default_speed]].",
    "alvo": "config#remember_speed_per_file",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set remember_speed_per_file <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set remember_speed_per_file false\ntoggle remember_speed_per_file",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "oul5yljo6n",
    "nome": "Volume",
    "resumo": "Volume atual, guardado entre sessões. O mesmo que [[xeuonzrwii|volume]] altera.",
    "alvo": "config#volume",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set volume <valor-json>",
     "parametros": "Inteiro de 0 a 100. Padrão: 80.",
     "exemplos": "set volume 80",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "swoisvqhwe",
    "nome": "Passo de volume",
    "resumo": "Quanto o volume muda a cada [[fdy3xadb5h|volume-step]], como nas setas para cima e para baixo.",
    "alvo": "config#volume_step",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set volume_step <valor-json>",
     "parametros": "Inteiro positivo; padrão 5. Padrão: 5.",
     "exemplos": "set volume_step 5",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "b6oqccsd3d",
    "nome": "Mudo",
    "resumo": "Se o som está silenciado. Alternado por [[ugtyo5yw6x|mute]].",
    "alvo": "config#muted",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set muted <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set muted false\ntoggle muted",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7vnit5lwo5",
    "nome": "Salto para trás",
    "resumo": "Quantos segundos [[ltwqriov5k|skip-back]] volta.",
    "alvo": "config#skip_back",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set skip_back <valor-json>",
     "parametros": "Segundos; padrão 10. Padrão: 10.",
     "exemplos": "set skip_back 10",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tvc5q6w72b",
    "nome": "Salto para a frente",
    "resumo": "Quantos segundos [[7wrfni2mgc|skip-forward]] avança.",
    "alvo": "config#skip_forward",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set skip_forward <valor-json>",
     "parametros": "Segundos; padrão 30. Padrão: 30.",
     "exemplos": "set skip_forward 30",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mgfekwhqut",
    "nome": "Salto curto",
    "resumo": "Chave reservada, sem efeito nesta versão: o salto curto vem do keymap, onde Shift+setas chamam [[btdee5lckz|seek]] -5 e +5. Para mudar o salto curto, troque esses atalhos com [[ftrrafixk7|bind]].",
    "alvo": "config#skip_small",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set skip_small <valor-json>",
     "parametros": "Segundos; padrão 5. Ignorada pelo programa. Padrão: 5.",
     "exemplos": "set skip_small 5",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tlrdjqttmv",
    "nome": "Retomar de onde parou",
    "resumo": "Quando ligada, cada arquivo reabre na posição em que foi deixado.",
    "alvo": "config#resume",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set resume <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set resume true\ntoggle resume",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7ocov5hds4",
    "nome": "Repetição",
    "resumo": "Modo de repetição da fila: desligado, a fila toda ou a faixa atual. Alterado por [[me6l27iu2k|repeat]].",
    "alvo": "config#repeat",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set repeat <valor-json>",
     "parametros": "off | all | one. Padrão: \"off\".",
     "exemplos": "set repeat \"off\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "5pbwmhe4lo",
    "nome": "Aleatório",
    "resumo": "Se a fila toca em ordem aleatória. Alternado por [[lvtwflbcoi|shuffle]].",
    "alvo": "config#shuffle",
    "categoria": "Configurações · Reprodução",
    "secoes": {
     "sintaxe": "set shuffle <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set shuffle false\ntoggle shuffle",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mrgihiuhvb",
    "nome": "Tempos prontos do timer",
    "resumo": "Minutos oferecidos no menu do timer de suspensão ([[4iyzyrzkon|sleep]]).",
    "alvo": "config#sleep_presets",
    "categoria": "Configurações · Timer de suspensão",
    "secoes": {
     "sintaxe": "set sleep_presets <valor-json>",
     "parametros": "Lista de inteiros, em minutos. Padrão: [5,10,15,20,30,45,60,90,120].",
     "exemplos": "set sleep_presets [5,10,15,20,30,45,60,90,120]",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "q6pybjyzgc",
    "nome": "Esmaecer ao dormir",
    "resumo": "Quando ligada, o volume desce aos poucos antes de o timer pausar a reprodução.",
    "alvo": "config#sleep_fade",
    "categoria": "Configurações · Timer de suspensão",
    "secoes": {
     "sintaxe": "set sleep_fade <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set sleep_fade true\ntoggle sleep_fade",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "2j7x4s6kvg",
    "nome": "Duração do esmaecimento",
    "resumo": "Quantos segundos antes do fim do timer o volume começa a descer, se [[q6pybjyzgc|sleep_fade]] estiver ligada.",
    "alvo": "config#sleep_fade_seconds",
    "categoria": "Configurações · Timer de suspensão",
    "secoes": {
     "sintaxe": "set sleep_fade_seconds <valor-json>",
     "parametros": "Segundos; padrão 30. Padrão: 30.",
     "exemplos": "set sleep_fade_seconds 30",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "paxukzbw6c",
    "nome": "Último tempo do timer",
    "resumo": "Minutos usados por [[5enweidw6z|sleep-toggle]] quando o timer é ligado sem tempo indicado. É atualizado a cada uso de [[4iyzyrzkon|sleep]].",
    "alvo": "config#sleep_last_minutes",
    "categoria": "Configurações · Timer de suspensão",
    "secoes": {
     "sintaxe": "set sleep_last_minutes <valor-json>",
     "parametros": "Minutos; padrão 30. Padrão: 30.",
     "exemplos": "set sleep_last_minutes 30",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "5uiz3aozmo",
    "nome": "Timer conta pausado",
    "resumo": "Quando ligada, o timer continua contando com a reprodução pausada; desligada, ele congela junto com a mídia.",
    "alvo": "config#sleep_counts_while_paused",
    "categoria": "Configurações · Timer de suspensão",
    "secoes": {
     "sintaxe": "set sleep_counts_while_paused <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set sleep_counts_while_paused false\ntoggle sleep_counts_while_paused",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "rvqnfo7mhb",
    "nome": "Tema",
    "resumo": "Nome do tema em uso, embutido, público ou importado. Alterado por [[eodwdplufx|theme]] e [[ckfb3kqvam|theme-cycle]]; o padrão é [[emeldnpay7|Grafite]].",
    "alvo": "config#theme",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set theme <valor-json>",
     "parametros": "Nome de um tema existente. Padrão: \"Grafite\".",
     "exemplos": "set theme \"Grafite\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "toadvown7o",
    "nome": "Cor de destaque",
    "resumo": "Cor que substitui a cor de destaque do tema. Vazia, vale a do tema. Alterada por [[kg2ffnjyhr|accent]].",
    "alvo": "config#accent",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set accent <valor-json>",
     "parametros": "#rrggbb ou vazio. Padrão: \"\".",
     "exemplos": "set accent \"\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "fhyxyjenxt",
    "nome": "Escala da interface",
    "resumo": "Multiplica o tamanho de fontes e espaçamentos da janela. Alterada por [[t4mzg7d3av|ui-zoom]].",
    "alvo": "config#ui_scale",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set ui_scale <valor-json>",
     "parametros": "Número de 0.7 a 2.0. Padrão: 1.0.",
     "exemplos": "set ui_scale 1.0",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "77ih6iw4wc",
    "nome": "Fonte da interface",
    "resumo": "Família de fonte do texto comum. Vazia, usa a fonte do sistema.",
    "alvo": "config#font_family",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set font_family <valor-json>",
     "parametros": "Nome de uma fonte instalada ou vazio. Padrão: \"\".",
     "exemplos": "set font_family \"\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "vdsekbll56",
    "nome": "Fonte dos títulos",
    "resumo": "Família de fonte do título da faixa no palco. Vazia, usa a mesma da interface.",
    "alvo": "config#display_font",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set display_font <valor-json>",
     "parametros": "Nome de uma fonte instalada ou vazio. Padrão: \"\".",
     "exemplos": "set display_font \"\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "c3eskafcar",
    "nome": "Barra de menus visível",
    "resumo": "Se a barra de menus aparece. Alternada por [[2m7aarreyy|menubar-toggle]].",
    "alvo": "config#show_menubar",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set show_menubar <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set show_menubar true\ntoggle show_menubar",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ezxk6aw4sk",
    "nome": "Barra lateral visível",
    "resumo": "Se a fila e os capítulos aparecem ao lado do palco. Alternada por [[psebyherap|sidebar-toggle]].",
    "alvo": "config#sidebar_visible",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set sidebar_visible <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set sidebar_visible true\ntoggle sidebar_visible",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "gvarqfxryt",
    "nome": "Mensagens na tela",
    "resumo": "Se as mensagens rápidas (velocidade, volume, timer…) aparecem sobre a janela, como as de [[dygt7jwtr3|osd]].",
    "alvo": "config#osd",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set osd <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set osd true\ntoggle osd",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4lpycvvanw",
    "nome": "Duração das mensagens",
    "resumo": "Por quantos milissegundos cada mensagem na tela fica visível.",
    "alvo": "config#osd_ms",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set osd_ms <valor-json>",
     "parametros": "Milissegundos; padrão 1300. Padrão: 1300.",
     "exemplos": "set osd_ms 1300",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "g353jol44w",
    "nome": "Sempre no topo",
    "resumo": "Mantém a janela acima das outras. Alternada por [[6rjd6gbh7t|on-top-toggle]].",
    "alvo": "config#always_on_top",
    "categoria": "Configurações · Aparência",
    "secoes": {
     "sintaxe": "set always_on_top <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set always_on_top false\ntoggle always_on_top",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "rgomtzy6cm",
    "nome": "Segunda cor",
    "resumo": "Segunda cor do degradê do botão play e da barra de progresso. Vazia, não há degradê. Alterada por [[niymekxvbs|accent2]].",
    "alvo": "config#accent2",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set accent2 <valor-json>",
     "parametros": "#rrggbb ou vazio. Padrão: \"\".",
     "exemplos": "set accent2 \"\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "2hxfe7x5i6",
    "nome": "Arredondamento",
    "resumo": "Raio dos cantos de botões, campos e painéis. -1 usa o raio do tema. Alterado por [[fsjd3prdeo|radius]].",
    "alvo": "config#radius",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set radius <valor-json>",
     "parametros": "Inteiro de -1 a 28, em pixels. Padrão: -1.",
     "exemplos": "set radius -1",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "nj4xzprv4d",
    "nome": "Densidade",
    "resumo": "Quanto espaço há entre os itens da interface. Alterada por [[7fmghrywgj|density]].",
    "alvo": "config#density",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set density <valor-json>",
     "parametros": "compact | normal | comfortable. Padrão: \"normal\".",
     "exemplos": "set density \"normal\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "xew47m56gj",
    "nome": "Traço dos ícones",
    "resumo": "Espessura das linhas dos ícones vetoriais. Alterada por [[lso2gaqf7s|icon-stroke]].",
    "alvo": "config#icon_stroke",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set icon_stroke <valor-json>",
     "parametros": "Número de 1.0 a 3.0. Padrão: 1.8.",
     "exemplos": "set icon_stroke 1.8",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "r25m7pshgk",
    "nome": "Fundo do palco",
    "resumo": "O que aparece atrás da capa: a própria capa desfocada, um brilho da cor de destaque, um papel de parede ou nada. Alterado por [[ki34pjg2sj|backdrop]].",
    "alvo": "config#backdrop",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set backdrop <valor-json>",
     "parametros": "cover | gradient | image | none. Padrão: \"cover\".",
     "exemplos": "set backdrop \"cover\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "jed3me32fu",
    "nome": "Papel de parede",
    "resumo": "Caminho da imagem usada quando [[r25m7pshgk|backdrop]] está em image. Definido por [[ypajbij2zi|wallpaper]].",
    "alvo": "config#backdrop_image",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set backdrop_image <valor-json>",
     "parametros": "Caminho de uma imagem ou vazio. Padrão: \"\".",
     "exemplos": "set backdrop_image \"\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mwgtw6ymcg",
    "nome": "Opacidade do fundo",
    "resumo": "Quanto o fundo do palco aparece. Alterada por [[453j2lio4t|backdrop-opacity]].",
    "alvo": "config#backdrop_opacity",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set backdrop_opacity <valor-json>",
     "parametros": "Número de 0 a 1. Padrão: 0.55.",
     "exemplos": "set backdrop_opacity 0.55",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "avmryhqnvt",
    "nome": "Desfoque do fundo",
    "resumo": "Quanto o fundo do palco é desfocado, de nítido a muito desfocado. Alterado por [[zm5qa3wiko|backdrop-blur]].",
    "alvo": "config#backdrop_blur",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set backdrop_blur <valor-json>",
     "parametros": "Inteiro de 0 a 100. Padrão: 80.",
     "exemplos": "set backdrop_blur 80",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7povztdkxm",
    "nome": "Brilho da cor",
    "resumo": "Intensidade do brilho da cor de destaque sobre o palco. Alterado por [[pwwa6vq5gu|glow]].",
    "alvo": "config#glow",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set glow <valor-json>",
     "parametros": "Inteiro de 0 a 120. Padrão: 34.",
     "exemplos": "set glow 34",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "5po4eni7vk",
    "nome": "Transparência da janela",
    "resumo": "Opacidade da janela inteira; 1 é totalmente opaca. Alterada por [[pmfxptlxh7|opacity]].",
    "alvo": "config#window_opacity",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set window_opacity <valor-json>",
     "parametros": "Número de 0.3 a 1. Padrão: 1.0.",
     "exemplos": "set window_opacity 1.0",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "6nrhkgfare",
    "nome": "Estilo da barra de progresso",
    "resumo": "Se a barra de progresso é dividida pelos capítulos ou contínua.",
    "alvo": "config#seek_style",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set seek_style <valor-json>",
     "parametros": "segments | continuous. Padrão: \"segments\".",
     "exemplos": "set seek_style \"segments\"",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "d6y5se522r",
    "nome": "Espessura da barra de progresso",
    "resumo": "Altura, em pixels, da barra de progresso.",
    "alvo": "config#seek_height",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set seek_height <valor-json>",
     "parametros": "Inteiro em pixels; padrão 4. Padrão: 4.",
     "exemplos": "set seek_height 4",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "mct7ablgxy",
    "nome": "Tamanho máximo da capa",
    "resumo": "Maior lado, em pixels, que a capa pode ocupar no palco. Alterado por [[mzrydnldul|cover-size]].",
    "alvo": "config#cover_max",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set cover_max <valor-json>",
     "parametros": "Inteiro em pixels; padrão 340. Padrão: 340.",
     "exemplos": "set cover_max 340",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tz5r73akvu",
    "nome": "Escala dos títulos",
    "resumo": "Multiplica o tamanho do título e do artista no palco. Alterada por [[tp6vu6rex7|title-scale]].",
    "alvo": "config#title_scale",
    "categoria": "Configurações · Aparência avançada",
    "secoes": {
     "sintaxe": "set title_scale <valor-json>",
     "parametros": "Número de 0.6 a 2. Padrão: 1.0.",
     "exemplos": "set title_scale 1.0",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ojvbhpo7kf",
    "nome": "Ícone na bandeja",
    "resumo": "Mostra o ReproDoctor na área de notificação do Windows, com controles rápidos.",
    "alvo": "config#tray",
    "categoria": "Configurações · Sistema",
    "secoes": {
     "sintaxe": "set tray <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set tray true\ntoggle tray",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "xfgna4nyiu",
    "nome": "Fechar para a bandeja",
    "resumo": "Quando ligada, fechar a janela só a esconde na bandeja; a reprodução continua. Depende de [[ojvbhpo7kf|tray]].",
    "alvo": "config#close_to_tray",
    "categoria": "Configurações · Sistema",
    "secoes": {
     "sintaxe": "set close_to_tray <valor-json>",
     "parametros": "true | false. Padrão: false.",
     "exemplos": "set close_to_tray false\ntoggle close_to_tray",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "7i2yewz7be",
    "nome": "Instância única",
    "resumo": "Quando ligada, abrir outro arquivo envia-o para a janela que já está aberta, em vez de abrir uma segunda.",
    "alvo": "config#single_instance",
    "categoria": "Configurações · Sistema",
    "secoes": {
     "sintaxe": "set single_instance <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set single_instance true\ntoggle single_instance",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "sdebeliv3t",
    "nome": "Plugins ativos",
    "resumo": "Se os plugins da pasta do usuário são carregados ao abrir o programa ou em [[dwimjxzge6|config-reload]].",
    "alvo": "config#plugins_enabled",
    "categoria": "Configurações · Sistema",
    "secoes": {
     "sintaxe": "set plugins_enabled <valor-json>",
     "parametros": "true | false. Padrão: true.",
     "exemplos": "set plugins_enabled true\ntoggle plugins_enabled",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4nxfw7bk6r",
    "nome": "Versão das configurações",
    "resumo": "Número que o programa usa para migrar o settings.json de versões antigas, como a troca da velocidade padrão de 0,5× para 1× na 2.1. Não é para ser editado à mão.",
    "alvo": "config#settings_version",
    "categoria": "Configurações · Sistema",
    "secoes": {
     "sintaxe": "set settings_version <valor-json>",
     "parametros": "Inteiro mantido pelo programa. Padrão: 2.",
     "exemplos": "set settings_version 2",
     "detalhes": "Guardada no settings.json da pasta do usuário. Também pode ser editada em Preferências ou com [[huale5qgjx|config-open]] settings.",
     "ver_tambem": "[[7u7efwopae|set]], [[diul3rgbiv|toggle]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "emeldnpay7",
    "nome": "Grafite",
    "resumo": "Tema padrão do ReproDoctor: grafite escuro e quente, com destaque dourado. Pensado para sumir e deixar a capa em primeiro plano.",
    "alvo": "tema#Grafite",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme Grafite",
     "parametros": "Tema escuro. Cor de destaque #d9a85b.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "chtjcecsq4",
    "nome": "Meia-noite",
    "resumo": "Azul-marinho profundo com destaque azul-celeste, para ouvir à noite sem cansar a vista.",
    "alvo": "tema#Meia-noite",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme Meia-noite",
     "parametros": "Tema escuro. Cor de destaque #7cc4ff.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "yqdezpdpn4",
    "nome": "Marfim",
    "resumo": "Tema claro, cor de papel marfim com destaque terracota, para ambientes iluminados.",
    "alvo": "tema#Marfim",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme Marfim",
     "parametros": "Tema claro. Cor de destaque #9b5c2e.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "25xv54oqww",
    "nome": "Sépia",
    "resumo": "Marrons de livro antigo com destaque âmbar; feito para audiolivros.",
    "alvo": "tema#Sépia",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme Sépia",
     "parametros": "Tema escuro. Cor de destaque #e9a35c.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "rjunljvtaf",
    "nome": "OLED",
    "resumo": "Preto absoluto, que apaga os pixels de telas OLED e economiza energia, com destaque turquesa.",
    "alvo": "tema#OLED",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme OLED",
     "parametros": "Tema escuro. Cor de destaque #5eead4.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "m4stfwohgc",
    "nome": "Floresta",
    "resumo": "Verdes de mata fechada com destaque de musgo claro. Chegou na versão 2.1, a pedido.",
    "alvo": "tema#Floresta",
    "categoria": "Temas · ReproDoctor",
    "secoes": {
     "sintaxe": "theme Floresta",
     "parametros": "Tema escuro. Cor de destaque #8fd19e.",
     "detalhes": "Tema original do ReproDoctor.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "ocyld4nmc4",
    "nome": "Dracula",
    "resumo": "Adaptação do tema público Dracula: fundo roxo-escuro e destaques em rosa e verde neon.",
    "alvo": "tema#Dracula",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Dracula",
     "parametros": "Tema escuro. Cor de destaque #bd93f9.",
     "detalhes": "Crédito: Zeno Rocha · draculatheme.com · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "t7hllkokzs",
    "nome": "Nord",
    "resumo": "Adaptação do tema público Nord: azuis árticos, frios e serenos.",
    "alvo": "tema#Nord",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Nord",
     "parametros": "Tema escuro. Cor de destaque #88c0d0.",
     "detalhes": "Crédito: Arctic Ice Studio & Sven Greb · nordtheme.com · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "hvytr2nt2j",
    "nome": "Gruvbox",
    "resumo": "Adaptação do tema público Gruvbox: tons retrô quentes de terra e laranja.",
    "alvo": "tema#Gruvbox",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Gruvbox",
     "parametros": "Tema escuro. Cor de destaque #fabd2f.",
     "detalhes": "Crédito: Pavel Pertsev (morhetz) · github.com/morhetz/gruvbox · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "5a4asssnzr",
    "nome": "Solarized Escuro",
    "resumo": "Adaptação da variante escura do Solarized, a paleta de contraste calibrado de Ethan Schoonover.",
    "alvo": "tema#Solarized Escuro",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Solarized Escuro",
     "parametros": "Tema escuro. Cor de destaque #268bd2.",
     "detalhes": "Crédito: Ethan Schoonover · ethanschoonover.com/solarized · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "bqry7qboqv",
    "nome": "Solarized Claro",
    "resumo": "Adaptação da variante clara do Solarized, com o mesmo contraste calibrado da escura.",
    "alvo": "tema#Solarized Claro",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Solarized Claro",
     "parametros": "Tema claro. Cor de destaque #268bd2.",
     "detalhes": "Crédito: Ethan Schoonover · ethanschoonover.com/solarized · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "6rjjuvjlat",
    "nome": "Catppuccin Mocha",
    "resumo": "Adaptação do Catppuccin Mocha: pastéis suaves sobre fundo escuro.",
    "alvo": "tema#Catppuccin Mocha",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Catppuccin Mocha",
     "parametros": "Tema escuro. Cor de destaque #cba6f7.",
     "detalhes": "Crédito: Catppuccin · catppuccin.com · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "rx34jo7ytl",
    "nome": "Catppuccin Latte",
    "resumo": "Adaptação do Catppuccin Latte: os pastéis do Catppuccin sobre fundo claro.",
    "alvo": "tema#Catppuccin Latte",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Catppuccin Latte",
     "parametros": "Tema claro. Cor de destaque #8839ef.",
     "detalhes": "Crédito: Catppuccin · catppuccin.com · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "4lco7s5yzw",
    "nome": "Tokyo Night",
    "resumo": "Adaptação do Tokyo Night: o azul e o violeta das luzes de Tóquio à noite.",
    "alvo": "tema#Tokyo Night",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Tokyo Night",
     "parametros": "Tema escuro. Cor de destaque #7aa2f7.",
     "detalhes": "Crédito: enkia · github.com/enkia/tokyo-night-vscode-theme · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "3omh7qmuax",
    "nome": "One Dark",
    "resumo": "Adaptação do One Dark, o tema escuro clássico do editor Atom.",
    "alvo": "tema#One Dark",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme One Dark",
     "parametros": "Tema escuro. Cor de destaque #61afef.",
     "detalhes": "Crédito: Atom (GitHub) · github.com/atom/one-dark-syntax · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "tfldmj6nuq",
    "nome": "Rosé Pine",
    "resumo": "Adaptação do Rosé Pine: tons de pinho e rosa, sóbrios e elegantes.",
    "alvo": "tema#Rosé Pine",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Rosé Pine",
     "parametros": "Tema escuro. Cor de destaque #ebbcba.",
     "detalhes": "Crédito: Rosé Pine · rosepinetheme.com · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   },
   {
    "id": "rpocyuhyhj",
    "nome": "Everforest",
    "resumo": "Adaptação do Everforest: verdes suaves e confortáveis para longas sessões.",
    "alvo": "tema#Everforest",
    "categoria": "Temas · Públicos",
    "secoes": {
     "sintaxe": "theme Everforest",
     "parametros": "Tema escuro. Cor de destaque #a7c080.",
     "detalhes": "Crédito: sainnhe · github.com/sainnhe/everforest · MIT. Adaptado com licença MIT.",
     "ver_tambem": "[[rvqnfo7mhb|theme]], [[ckfb3kqvam|theme-cycle]], [[zk7clkqm5j|theme-export]]"
    },
    "historico": [
     {
      "data": "2026-12-11",
      "versao": "2.2.0",
      "tipo": "criacao",
      "descricao": "Entrada criada na adoção do Protocolo do Dicionário Atômico 0.4."
     }
    ]
   }
  ]
 },
 "settings": {
  "settings_version": 2,
  "engine": "auto",
  "default_speed": 1.0,
  "speed_step": 0.05,
  "speed_presets": [
   0.5,
   0.75,
   1.0,
   1.25,
   1.5,
   1.75,
   2.0,
   2.5,
   3.0
  ],
  "remember_speed_per_file": false,
  "volume": 80,
  "volume_step": 5,
  "muted": false,
  "skip_back": 10,
  "skip_forward": 30,
  "skip_small": 5,
  "resume": true,
  "repeat": "off",
  "shuffle": false,
  "sleep_presets": [
   5,
   10,
   15,
   20,
   30,
   45,
   60,
   90,
   120
  ],
  "sleep_fade": true,
  "sleep_fade_seconds": 30,
  "sleep_last_minutes": 30,
  "sleep_counts_while_paused": false,
  "theme": "Grafite",
  "accent": "",
  "ui_scale": 1.0,
  "font_family": "",
  "display_font": "",
  "show_menubar": true,
  "sidebar_visible": true,
  "osd": true,
  "osd_ms": 1300,
  "always_on_top": false,
  "accent2": "",
  "radius": -1,
  "density": "normal",
  "icon_stroke": 1.8,
  "backdrop": "cover",
  "backdrop_image": "",
  "backdrop_opacity": 0.55,
  "backdrop_blur": 80,
  "glow": 34,
  "window_opacity": 1.0,
  "seek_style": "segments",
  "seek_height": 4,
  "cover_max": 340,
  "title_scale": 1.0,
  "tray": true,
  "close_to_tray": false,
  "single_instance": true,
  "plugins_enabled": true
 }
};
