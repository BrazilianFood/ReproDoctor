"""Documentação de cada chave do settings.json e de cada tema embutido.

Documentar é viver: `tools/gen_docs.py` se recusa a gerar a documentação se
uma chave de `settings.DEFAULTS` ou um tema embutido ficar sem descrição aqui.
É daqui que saem as entradas de configuração e de tema do Dicionário Atômico
(docs/dicionario/dicionario.json).

Ligações: `{{comando:speed}}`, `{{config:default_speed}}` e `{{tema:Grafite}}`
apontam para outras entradas do dicionário. No export elas viram `[[id|texto]]`
(Protocolo do Dicionário Atômico 0.4, S2 e I2); na tela, só o texto.
"""

# Grupo → chaves, na ordem em que aparecem no dicionário.
GROUPS = {
    "Reprodução": ["engine", "default_speed", "speed_step", "speed_presets", "remember_speed_per_file",
                   "volume", "volume_step", "muted", "skip_back", "skip_forward", "skip_small",
                   "resume", "repeat", "shuffle"],
    "Timer de suspensão": ["sleep_presets", "sleep_fade", "sleep_fade_seconds", "sleep_last_minutes",
                           "sleep_counts_while_paused"],
    "Aparência": ["theme", "accent", "ui_scale", "font_family", "display_font", "show_menubar",
                  "sidebar_visible", "osd", "osd_ms", "always_on_top"],
    "Aparência avançada": ["accent2", "radius", "density", "icon_stroke", "backdrop", "backdrop_image",
                           "backdrop_opacity", "backdrop_blur", "glow", "window_opacity", "seek_style",
                           "seek_height", "cover_max", "title_scale"],
    "Sistema": ["tray", "close_to_tray", "single_instance", "plugins_enabled", "settings_version"],
}

# chave → (nome, resumo, valores aceitos)
SETTING_DOCS = {
    # Reprodução
    "engine": ("Motor de reprodução",
               "Escolhe quem toca a mídia: o libVLC, que abre praticamente qualquer formato, ou o Qt Multimedia "
               "com o Media Foundation do Windows. Em auto, usa o VLC quando ele está instalado.",
               "auto | vlc | qt. Vale a partir da próxima abertura do programa."),
    "default_speed": ("Velocidade padrão",
                      "Velocidade com que toda mídia começa e para onde {{comando:speed-reset}} volta. "
                      "É 1× desde a versão 2.1; nas versões 1.0 e 2.0 era 0,5×.",
                      "Número de 0.1 a 4.0."),
    "speed_step": ("Passo de velocidade",
                   "Quanto a velocidade sobe ou desce a cada {{comando:speed-step}}, como nas teclas ] e [.",
                   "Número positivo; padrão 0.05."),
    "speed_presets": ("Velocidades prontas",
                      "Lista de velocidades oferecidas no menu Velocidade e percorridas por {{comando:speed-cycle}} "
                      "quando ele é chamado sem argumentos.",
                      "Lista de números, por exemplo [0.75, 1, 1.5, 2]."),
    "remember_speed_per_file": ("Lembrar velocidade por arquivo",
                                "Quando ligada, cada arquivo volta a tocar na última velocidade usada nele, em vez "
                                "da {{config:default_speed}}.",
                                "true | false."),
    "volume": ("Volume",
               "Volume atual, guardado entre sessões. O mesmo que {{comando:volume}} altera.",
               "Inteiro de 0 a 100."),
    "volume_step": ("Passo de volume",
                    "Quanto o volume muda a cada {{comando:volume-step}}, como nas setas para cima e para baixo.",
                    "Inteiro positivo; padrão 5."),
    "muted": ("Mudo",
              "Se o som está silenciado. Alternado por {{comando:mute}}.",
              "true | false."),
    "skip_back": ("Salto para trás",
                  "Quantos segundos {{comando:skip-back}} volta.",
                  "Segundos; padrão 10."),
    "skip_forward": ("Salto para a frente",
                     "Quantos segundos {{comando:skip-forward}} avança.",
                     "Segundos; padrão 30."),
    "skip_small": ("Salto curto",
                   "Chave reservada, sem efeito nesta versão: o salto curto vem do keymap, onde Shift+setas "
                   "chamam {{comando:seek}} -5 e +5. Para mudar o salto curto, troque esses atalhos com "
                   "{{comando:bind}}.",
                   "Segundos; padrão 5. Ignorada pelo programa."),
    "resume": ("Retomar de onde parou",
               "Quando ligada, cada arquivo reabre na posição em que foi deixado.",
               "true | false."),
    "repeat": ("Repetição",
               "Modo de repetição da fila: desligado, a fila toda ou a faixa atual. Alterado por {{comando:repeat}}.",
               "off | all | one."),
    "shuffle": ("Aleatório",
                "Se a fila toca em ordem aleatória. Alternado por {{comando:shuffle}}.",
                "true | false."),
    # Timer
    "sleep_presets": ("Tempos prontos do timer",
                      "Minutos oferecidos no menu do timer de suspensão ({{comando:sleep}}).",
                      "Lista de inteiros, em minutos."),
    "sleep_fade": ("Esmaecer ao dormir",
                   "Quando ligada, o volume desce aos poucos antes de o timer pausar a reprodução.",
                   "true | false."),
    "sleep_fade_seconds": ("Duração do esmaecimento",
                           "Quantos segundos antes do fim do timer o volume começa a descer, se "
                           "{{config:sleep_fade}} estiver ligada.",
                           "Segundos; padrão 30."),
    "sleep_last_minutes": ("Último tempo do timer",
                           "Minutos usados por {{comando:sleep-toggle}} quando o timer é ligado sem tempo indicado. "
                           "É atualizado a cada uso de {{comando:sleep}}.",
                           "Minutos; padrão 30."),
    "sleep_counts_while_paused": ("Timer conta pausado",
                                  "Quando ligada, o timer continua contando com a reprodução pausada; desligada, "
                                  "ele congela junto com a mídia.",
                                  "true | false."),
    # Aparência
    "theme": ("Tema",
              "Nome do tema em uso, embutido, público ou importado. Alterado por {{comando:theme}} e "
              "{{comando:theme-cycle}}; o padrão é {{tema:Grafite}}.",
              "Nome de um tema existente."),
    "accent": ("Cor de destaque",
               "Cor que substitui a cor de destaque do tema. Vazia, vale a do tema. Alterada por {{comando:accent}}.",
               "#rrggbb ou vazio."),
    "ui_scale": ("Escala da interface",
                 "Multiplica o tamanho de fontes e espaçamentos da janela. Alterada por {{comando:ui-zoom}}.",
                 "Número de 0.7 a 2.0."),
    "font_family": ("Fonte da interface",
                    "Família de fonte do texto comum. Vazia, usa a fonte do sistema.",
                    "Nome de uma fonte instalada ou vazio."),
    "display_font": ("Fonte dos títulos",
                     "Família de fonte do título da faixa no palco. Vazia, usa a mesma da interface.",
                     "Nome de uma fonte instalada ou vazio."),
    "show_menubar": ("Barra de menus visível",
                     "Se a barra de menus aparece. Alternada por {{comando:menubar-toggle}}.",
                     "true | false."),
    "sidebar_visible": ("Barra lateral visível",
                        "Se a fila e os capítulos aparecem ao lado do palco. Alternada por {{comando:sidebar-toggle}}.",
                        "true | false."),
    "osd": ("Mensagens na tela",
            "Se as mensagens rápidas (velocidade, volume, timer…) aparecem sobre a janela, como as de {{comando:osd}}.",
            "true | false."),
    "osd_ms": ("Duração das mensagens",
               "Por quantos milissegundos cada mensagem na tela fica visível.",
               "Milissegundos; padrão 1300."),
    "always_on_top": ("Sempre no topo",
                      "Mantém a janela acima das outras. Alternada por {{comando:on-top-toggle}}.",
                      "true | false."),
    # Aparência avançada
    "accent2": ("Segunda cor",
                "Segunda cor do degradê do botão play e da barra de progresso. Vazia, não há degradê. "
                "Alterada por {{comando:accent2}}.",
                "#rrggbb ou vazio."),
    "radius": ("Arredondamento",
               "Raio dos cantos de botões, campos e painéis. -1 usa o raio do tema. Alterado por {{comando:radius}}.",
               "Inteiro de -1 a 28, em pixels."),
    "density": ("Densidade",
                "Quanto espaço há entre os itens da interface. Alterada por {{comando:density}}.",
                "compact | normal | comfortable."),
    "icon_stroke": ("Traço dos ícones",
                    "Espessura das linhas dos ícones vetoriais. Alterada por {{comando:icon-stroke}}.",
                    "Número de 1.0 a 3.0."),
    "backdrop": ("Fundo do palco",
                 "O que aparece atrás da capa: a própria capa desfocada, um brilho da cor de destaque, um papel de "
                 "parede ou nada. Alterado por {{comando:backdrop}}.",
                 "cover | gradient | image | none."),
    "backdrop_image": ("Papel de parede",
                       "Caminho da imagem usada quando {{config:backdrop}} está em image. Definido por "
                       "{{comando:wallpaper}}.",
                       "Caminho de uma imagem ou vazio."),
    "backdrop_opacity": ("Opacidade do fundo",
                         "Quanto o fundo do palco aparece. Alterada por {{comando:backdrop-opacity}}.",
                         "Número de 0 a 1."),
    "backdrop_blur": ("Desfoque do fundo",
                      "Quanto o fundo do palco é desfocado, de nítido a muito desfocado. Alterado por "
                      "{{comando:backdrop-blur}}.",
                      "Inteiro de 0 a 100."),
    "glow": ("Brilho da cor",
             "Intensidade do brilho da cor de destaque sobre o palco. Alterado por {{comando:glow}}.",
             "Inteiro de 0 a 120."),
    "window_opacity": ("Transparência da janela",
                       "Opacidade da janela inteira; 1 é totalmente opaca. Alterada por {{comando:opacity}}.",
                       "Número de 0.3 a 1."),
    "seek_style": ("Estilo da barra de progresso",
                   "Se a barra de progresso é dividida pelos capítulos ou contínua.",
                   "segments | continuous."),
    "seek_height": ("Espessura da barra de progresso",
                    "Altura, em pixels, da barra de progresso.",
                    "Inteiro em pixels; padrão 4."),
    "cover_max": ("Tamanho máximo da capa",
                  "Maior lado, em pixels, que a capa pode ocupar no palco. Alterado por {{comando:cover-size}}.",
                  "Inteiro em pixels; padrão 340."),
    "title_scale": ("Escala dos títulos",
                    "Multiplica o tamanho do título e do artista no palco. Alterada por {{comando:title-scale}}.",
                    "Número de 0.6 a 2."),
    # Sistema
    "tray": ("Ícone na bandeja",
             "Mostra o ReproDoctor na área de notificação do Windows, com controles rápidos.",
             "true | false."),
    "close_to_tray": ("Fechar para a bandeja",
                      "Quando ligada, fechar a janela só a esconde na bandeja; a reprodução continua. "
                      "Depende de {{config:tray}}.",
                      "true | false."),
    "single_instance": ("Instância única",
                        "Quando ligada, abrir outro arquivo envia-o para a janela que já está aberta, em vez de abrir "
                        "uma segunda.",
                        "true | false."),
    "plugins_enabled": ("Plugins ativos",
                        "Se os plugins da pasta do usuário são carregados ao abrir o programa ou em "
                        "{{comando:config-reload}}.",
                        "true | false."),
    "settings_version": ("Versão das configurações",
                         "Número que o programa usa para migrar o settings.json de versões antigas, como a troca da "
                         "velocidade padrão de 0,5× para 1× na 2.1. Não é para ser editado à mão.",
                         "Inteiro mantido pelo programa."),
}

# Chaves de estado: guardam a sessão, não são preferências. Ficam fora do dicionário.
STATE_KEYS = ("playlist", "current", "positions", "speeds", "bookmarks", "recent", "geometry", "splitter")

THEME_DOCS = {
    "Grafite": "Tema padrão do ReproDoctor: grafite escuro e quente, com destaque dourado. Pensado para sumir e "
               "deixar a capa em primeiro plano.",
    "Meia-noite": "Azul-marinho profundo com destaque azul-celeste, para ouvir à noite sem cansar a vista.",
    "Marfim": "Tema claro, cor de papel marfim com destaque terracota, para ambientes iluminados.",
    "Sépia": "Marrons de livro antigo com destaque âmbar; feito para audiolivros.",
    "OLED": "Preto absoluto, que apaga os pixels de telas OLED e economiza energia, com destaque turquesa.",
    "Floresta": "Verdes de mata fechada com destaque de musgo claro. Chegou na versão 2.1, a pedido.",
    "Dracula": "Adaptação do tema público Dracula: fundo roxo-escuro e destaques em rosa e verde neon.",
    "Nord": "Adaptação do tema público Nord: azuis árticos, frios e serenos.",
    "Gruvbox": "Adaptação do tema público Gruvbox: tons retrô quentes de terra e laranja.",
    "Solarized Escuro": "Adaptação da variante escura do Solarized, a paleta de contraste calibrado de Ethan Schoonover.",
    "Solarized Claro": "Adaptação da variante clara do Solarized, com o mesmo contraste calibrado da escura.",
    "Catppuccin Mocha": "Adaptação do Catppuccin Mocha: pastéis suaves sobre fundo escuro.",
    "Catppuccin Latte": "Adaptação do Catppuccin Latte: os pastéis do Catppuccin sobre fundo claro.",
    "Tokyo Night": "Adaptação do Tokyo Night: o azul e o violeta das luzes de Tóquio à noite.",
    "One Dark": "Adaptação do One Dark, o tema escuro clássico do editor Atom.",
    "Rosé Pine": "Adaptação do Rosé Pine: tons de pinho e rosa, sóbrios e elegantes.",
    "Everforest": "Adaptação do Everforest: verdes suaves e confortáveis para longas sessões.",
}
