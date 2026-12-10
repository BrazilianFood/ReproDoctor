# Aparência: até onde você quiser ir

A aparência tem quatro camadas, da mais simples à mais poderosa. Cada camada vence a anterior.

| Camada | O que muda | Como |
|---|---|---|
| 1. **Tema** | Todas as cores, raio e fontes | `theme "Nord"` · [TEMAS.md](TEMAS.md) |
| 2. **Ajustes de aparência** | Fundo do palco, degradê, densidade, traço, transparência… | comandos abaixo · Preferências ▸ Aparência · menu Exibir ▸ Aparência |
| 3. **`user.qss`** | Qualquer detalhe de qualquer widget, com CSS do Qt | `config-open qss` |
| 4. **Plugins** | Lógica: trocar de tema por horário, por arquivo, por gênero… | [PERSONALIZACAO.md](PERSONALIZACAO.md#5-plugins) |

## Ajustes de aparência

Todos ficam no `settings.json`, valem para qualquer tema e têm comando próprio.

| Comando | Chave | Valores | Efeito |
|---|---|---|---|
| `accent #rrggbb` | `accent` | cor ou `reset` | Cor de destaque |
| `accent2 #rrggbb` | `accent2` | cor ou `reset` | Segunda cor: **degradê** no botão play e na barra de progresso |
| `backdrop cover` | `backdrop` | `cover` · `gradient` · `image` · `none` | Fundo do palco: capa desfocada, brilho da cor, papel de parede ou liso |
| `wallpaper "C:\foto.jpg"` | `backdrop_image` | caminho ou `none` | Papel de parede do palco (liga o modo `image`) |
| `backdrop-blur 80` | `backdrop_blur` | 0–100 | Desfoque da capa ou do papel de parede |
| `backdrop-opacity 0.55` | `backdrop_opacity` | 0–1 | Força da imagem de fundo |
| `glow 34` | `glow` | 0–120 | Brilho da cor de destaque no palco |
| `density comfortable` | `density` | `compact` · `normal` · `comfortable` | Espaçamento de listas e botões |
| `radius 20` | `radius` | 0–28 ou `reset` | Arredondamento de cantos, em qualquer tema |
| `icon-stroke 2.2` | `icon_stroke` | 1,0–3,0 | Espessura dos ícones vetoriais |
| `title-scale 1.2` | `title_scale` | 0,6–2 | Tamanho dos títulos em serifa |
| `cover-size 420` | `cover_max` | px | Lado máximo da capa |
| `opacity 0.92` | `window_opacity` | 0,3–1 | Transparência da janela inteira |
| `set seek_style "continuous"` | `seek_style` | `segments` · `continuous` | Barra segmentada por capítulos ou contínua |
| `set seek_height 6` | `seek_height` | 2–10 | Espessura da barra de progresso |
| `ui-zoom 1.1` | `ui_scale` | 0,7–2 | Escala de todas as fontes |
| `appearance-reset` | todas acima | — | Volta tudo ao de fábrica (mantém o tema) |

As fontes da interface e dos títulos ficam em Preferências ▸ Aparência (chaves `font_family` e `display_font`).

## Receitas

Como tudo é comando, uma aparência inteira cabe numa linha e pode ir para uma tecla no `keymap.conf`:

```text
# Cinema: fundo liso e escuro, janela levemente translúcida
Ctrl+Alt+1   theme OLED; backdrop none; opacity 0.96; density compact

# Leitura noturna de audiolivro: quente, títulos grandes, capa como papel de parede
Ctrl+Alt+2   theme Sépia; backdrop cover; backdrop-blur 95; glow 60; title-scale 1.25

# Vitrine: Catppuccin com degradê ciano e cantos bem redondos
Ctrl+Alt+3   theme "Catppuccin Mocha"; accent2 #89dceb; radius 20; density comfortable

# Minha foto de fundo
Ctrl+Alt+4   wallpaper "C:\Users\voce\Pictures\praia.jpg"; backdrop-blur 30; backdrop-opacity 0.8
```

![Catppuccin com degradê](img/aparencia-enriquecida.png)

## `user.qss`: o último degrau

Aplicado depois de tudo, vence qualquer tema. Nomes úteis:

| Seletor | Parte |
|---|---|
| `#Sidebar` | Barra lateral |
| `#Transport` | Barra de controles |
| `QToolButton#Pill` | Cápsulas de velocidade e timer (`[active="true"]` quando ligadas) |
| `QToolButton#Segment` | Abas Fila · Capítulos · Marcadores |
| `QPushButton#Chip` | Botões dos painéis |
| `QPushButton#Primary` | Botão principal dos diálogos |
| `#Palette` | Paleta de comandos |
| `QLabel#Display` · `QLabel#H2` | Títulos em serifa |
| `QLabel#Mono` | Tempos |

```css
QToolButton#Pill { border-radius: 4px; }
QLabel#Display { color: #f0c97f; font-style: italic; }
#Sidebar { border: none; }
```

Referência completa: https://doc.qt.io/qt-5/stylesheet-reference.html
