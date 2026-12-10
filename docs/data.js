// Gerado por tools/gen_docs.py — não edite à mão.
window.RD = {
 "version": "2.1.0",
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
   "args": "[index|manual|comandos|temas|aparencia|personalizacao|instalacao|arquitetura|filosofia]",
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
