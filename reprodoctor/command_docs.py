"""Documentar é viver: a descrição de cada comando embutido.

O registro (commands.py) completa com este dicionário a documentação de
qualquer comando que não a traga consigo. ``tools/gen_docs.py`` se recusa a
gerar a referência se algum comando ficar sem descrição — inclusive os de
plugins, que devem passar ``doc=`` em ``api.command``.
"""

DOCS = {
    # Reprodução
    "play-pause": "Alterna entre tocar e pausar. Sem nada carregado, abre o seletor de arquivos.",
    "play": "Toca (ou retoma) a mídia atual.",
    "pause": "Pausa sem perder a posição.",
    "stop": "Para e volta ao início, guardando a posição para retomar depois.",
    "next": "Vai para o próximo item da fila (respeita aleatório e repetir).",
    "prev": "Volta ao início da faixa; se já estiver nos primeiros 5 s, vai para a anterior.",
    "skip-back": "Volta o número de segundos definido em skip_back (padrão 10).",
    "skip-forward": "Avança o número de segundos definido em skip_forward (padrão 30).",
    "goto-time": "Pergunta um tempo (hh:mm:ss, mm:ss, segundos ou %) e salta para ele.",
    "play-index": "Toca o n-ésimo item da fila (começa em 1).",
    # Velocidade
    "speed-add": "Soma (ou subtrai) um valor à velocidade atual. Ex.: speed-add -0.1",
    "speed-step": "Anda n passos de speed_step (padrão 0,05). Ex.: speed-step +2",
    "speed-mul": "Multiplica a velocidade. Ex.: speed-mul 2 dobra; speed-mul 0.5 reduz à metade.",
    "speed-reset": "Volta à velocidade padrão (default_speed, 1× de fábrica).",
    "speed-cycle": "Avança para o próximo valor da lista; sem lista, usa speed_presets.",
    "speed-dialog": "Abre uma caixa para digitar a velocidade exata.",
    # Volume
    "volume": "Define o volume absoluto. Até 200% com o motor VLC; até 100% no Media Foundation.",
    "volume-add": "Soma (ou subtrai) pontos percentuais ao volume.",
    "volume-step": "Anda n passos de volume_step (padrão 5%).",
    "mute": "Liga ou desliga o mudo, preservando o volume.",
    # Capítulos
    "chapter-next": "Pula para o início do próximo capítulo.",
    "chapter-prev": "Volta ao início do capítulo; se já estiver no começo, vai ao anterior.",
    "chapter": "Salta para o capítulo de número n (começa em 1).",
    # Timer
    "sleep": "Pausa depois de N minutos de reprodução (aceita frações: sleep 0.5 = 30 s).",
    "sleep-end-track": "Pausa quando a faixa atual terminar, sem avançar a fila.",
    "sleep-end-chapter": "Pausa ao fim do capítulo atual (precisa de capítulos).",
    "sleep-off": "Desliga o timer e restaura o volume, se estava em fade.",
    "sleep-extend": "Acrescenta minutos ao timer (padrão 5); se desligado, liga com esse tempo.",
    "sleep-dialog": "Pergunta a quantidade de minutos.",
    # Marcadores e fila
    "bookmark-add": "Marca a posição atual; sem rótulo, pergunta (sugere o nome do capítulo).",
    "bookmark-next": "Salta para o próximo marcador deste arquivo (volta ao primeiro no fim).",
    "bookmark-prev": "Salta para o marcador anterior deste arquivo.",
    "repeat": "off = sem repetição · all = toda a fila · one = faixa atual · cycle = alterna.",
    "shuffle": "Liga/desliga a ordem aleatória; aceita on ou off explicitamente.",
    "playlist-save": "Salva a fila em M3U8 (pergunta o arquivo se não informado).",
    "playlist-load": "Carrega M3U, M3U8 ou PLS e começa a tocar.",
    "playlist-clear": "Esvazia a fila e para a reprodução.",
    "playlist-remove": "Remove os itens selecionados na fila.",
    "playlist-sort": "Ordena a fila: natural (Cap 2 antes de Cap 10), name, path, reverse ou random.",
    # Arquivos
    "open-files": "Abre o seletor de arquivos e toca o primeiro escolhido.",
    "open-folder": "Abre uma pasta inteira (com subpastas) em ordem natural.",
    "open-url": "Abre um endereço http/https/rtsp/mms; sem argumento, pergunta.",
    "open": "Adiciona caminhos (arquivos, pastas, playlists ou URLs) e toca o primeiro.",
    "enqueue": "Adiciona caminhos ao fim da fila sem interromper o que está tocando.",
    "reveal-in-folder": "Abre o Explorer com o arquivo atual selecionado.",
    "copy-path": "Copia o caminho do arquivo atual para a área de transferência.",
    "copy-timestamp": "Copia o tempo atual (mm:ss) para a área de transferência.",
    # Interface
    "palette": "Abre a paleta de comandos: busque por nome ou digite um comando com argumentos.",
    "fullscreen": "Alterna a tela cheia; os controles somem quando o mouse para sobre um vídeo.",
    "fullscreen-exit": "Sai da tela cheia ou do modo mini e devolve o teclado aos atalhos.",
    "sidebar-toggle": "Mostra ou esconde a barra lateral (Fila, Capítulos, Marcadores).",
    "menubar-toggle": "Mostra ou esconde a barra de menus.",
    "mini-toggle": "Modo mini: só a barra de controles, numa janela estreita.",
    "on-top-toggle": "Mantém a janela acima das outras.",
    "theme": "Aplica um tema pelo nome (embutido, público ou seu). Use aspas se houver espaço.",
    "theme-cycle": "Passa para o próximo tema da lista.",
    "accent": "Troca a cor de destaque de qualquer tema; reset volta à cor do tema.",
    "ui-zoom": "Escala as fontes da interface: +0.1, -0.1 ou um valor absoluto (0,7 a 2).",
    "osd": "Mostra uma mensagem flutuante — útil para dar retorno em macros.",
    "info": "Mostra título, posição, velocidade e motor no OSD.",
    "help-keys": "Lista todos os atalhos do seu keymap, agrupados por categoria.",
    "preferences": "Abre as preferências (reprodução, timer, aparência, sistema).",
    "keymap-editor": "Abre o editor visual de atalhos, com gravação de teclas e detecção de conflitos.",
    "about": "Versão, motor em uso, contagem de comandos, atalhos e temas.",
    # Vídeo
    "snapshot": "Salva o quadro atual do vídeo em PNG na pasta Imagens.",
    "sub-cycle": "Passa para a próxima legenda (motor VLC).",
    "sub-load": "Carrega uma legenda externa (.srt, .ass, .vtt…). Arrastar o arquivo também funciona.",
    "sub-delay": "Atrasa (+) ou adianta (−) a legenda em milissegundos (motor VLC).",
    "audio-cycle": "Passa para a próxima faixa de áudio — útil em filmes dublados (motor VLC).",
    "audio-delay": "Atrasa (+) ou adianta (−) o áudio em milissegundos (motor VLC).",
    "aspect": "Força uma proporção de imagem; reset volta à automática (motor VLC).",
    "aspect-cycle": "Alterna entre as proporções comuns (motor VLC).",
    "equalizer": "Aplica um preset do equalizador pelo número, ou off (motor VLC).",
    # Sistema
    "unbind": "Remove uma tecla do keymap.conf e recarrega os atalhos.",
    "toggle": "Inverte uma preferência booleana. Ex.: toggle osd",
    "config-open": "Abre a pasta do usuário ou um dos arquivos de configuração no editor.",
    "theme-export": "Grava o tema atual como .json editável na pasta de temas.",
    "quit": "Salva tudo e fecha o programa (mesmo com 'fechar para a bandeja' ligado).",
    # Aparência
    "backdrop-blur": "Quanto desfocar a capa ou o papel de parede no fundo do palco (0 = nítido).",
    "backdrop-opacity": "Opacidade da imagem de fundo do palco (0 = invisível, 1 = plena).",
    "glow": "Intensidade do brilho da cor de destaque no palco (0 desliga).",
    "density": "Espaçamento das listas e botões: compact, normal ou comfortable.",
    "radius": "Arredondamento dos cantos em px, para qualquer tema; reset volta ao do tema.",
    "icon-stroke": "Espessura do traço dos ícones vetoriais (1,0 fino … 3,0 grosso).",
    "opacity": "Transparência da janela inteira (0,3 a 1).",
    "cover-size": "Lado máximo da capa no palco, em pixels.",
    "title-scale": "Tamanho dos títulos em serifa, relativo ao padrão.",
    # Dicionário Atômico (2.2)
    "dictionary": "Sem argumento, abre o Dicionário do ReproDoctor. Com um termo (comando, chave de "
                  "configuração, tema ou nome), mostra o resumo da entrada na tela, como uma glosa.",
}
