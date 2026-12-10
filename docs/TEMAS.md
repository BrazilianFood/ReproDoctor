# Temas

São 17 de fábrica em três famílias, e quantos mais você quiser. Troque com `theme "<nome>"`, pelo menu
Exibir ▸ Tema, nas Preferências ou com `Ctrl+Alt+T` (`theme-cycle`).

## Da casa: família ReproDoctor

| Tema | Clima | Destaque |
|---|---|---|
| **Grafite** | escuro, ouro velho, o padrão | `#d9a85b` |
| **Meia-noite** | azul profundo | `#7cc4ff` |
| **Marfim** | claro, papel e conhaque | `#9b5c2e` |
| **Sépia** | escuro quente, de biblioteca | `#e9a35c` |
| **OLED** | preto absoluto, turquesa | `#5eead4` |
| **Floresta** | verde de mata, degradê para musgo, títulos em Palatino | `#8fd19e` → `#c9e4a5` |

![Floresta](img/tema-floresta.png)

## Aparências públicas

Paletas abertas e consagradas pela comunidade, traduzidas para os tokens do ReproDoctor. As cores
seguem as paletas oficiais; ajustes mínimos de contraste estão nos tons de apoio (`muted`, `border`).
Cada uma traz `accent2`, então o botão play e a barra ganham o degradê característico.

| Tema | Autoria · origem | Licença |
|---|---|---|
| **Dracula** | Zeno Rocha · draculatheme.com | MIT |
| **Nord** | Arctic Ice Studio & Sven Greb · nordtheme.com | MIT |
| **Gruvbox** | Pavel Pertsev (morhetz) · github.com/morhetz/gruvbox | MIT |
| **Solarized Escuro** | Ethan Schoonover · ethanschoonover.com/solarized | MIT |
| **Solarized Claro** | Ethan Schoonover | MIT |
| **Catppuccin Mocha** | Catppuccin · catppuccin.com | MIT |
| **Catppuccin Latte** | Catppuccin | MIT |
| **Tokyo Night** | enkia · github.com/enkia/tokyo-night-vscode-theme | MIT |
| **One Dark** | Atom (GitHub) · github.com/atom/one-dark-syntax | MIT |
| **Rosé Pine** | Rosé Pine · rosepinetheme.com | MIT |
| **Everforest** | sainnhe · github.com/sainnhe/everforest | MIT |

<p>
<img src="img/publico-dracula.png" width="32%"> <img src="img/publico-nord.png" width="32%"> <img src="img/publico-catppuccin-mocha.png" width="32%">
<img src="img/publico-gruvbox.png" width="32%"> <img src="img/publico-tokyo-night.png" width="32%"> <img src="img/publico-solarized-claro.png" width="32%">
</p>

O crédito de cada tema aparece também no próprio programa: passe o mouse sobre o tema na lista das
Preferências.

## Importando qualquer tema público

Milhares de temas prontos existem em três formatos abertos, e o ReproDoctor converte os três:

| Formato | Onde encontrar | Exemplo no repositório |
|---|---|---|
| **base16 / base24** (`.yaml`) | github.com/tinted-theming | `examples/themes/aurora.base16.yaml` |
| **Tema do VS Code** (`.json`, aceita comentários) | pasta `themes/` de qualquer extensão de tema | `examples/themes/neblina.vscode.json` |
| **Esquema do Windows Terminal** (`.json`) | windowsterminalthemes.dev, ou o próprio `settings.json` do Terminal | `examples/themes/brasa.windows-terminal.json` |

```text
theme-import "C:\Downloads\dracula.yml"
```

Ou use Exibir ▸ Tema ▸ *Importar tema público…*, ou o botão nas Preferências. O resultado vira um `.json`
editável em `%APPDATA%\ReproDoctor\themes` e entra na família **Seus temas**.

Como a conversão escolhe as cores:

- **base16**: `base00` → superfície, `base01`/`base02` → camadas, `base05` → texto, `base04` → apagado,
  `base0D` → destaque, `base0E` → segunda cor, `base08` → perigo.
- **VS Code**: `editor.background`/`editor.foreground` → superfície e texto, `sideBar.background` → fundo,
  `button.background` → destaque, `textLink.activeForeground` → segunda cor.
- **Windows Terminal**: `background`/`foreground`, `blue` → destaque, `purple` → segunda cor, `red` → perigo.
- Claro ou escuro é decidido pela luminância do fundo.

## Criando o seu do zero

`theme-export` grava o tema atual como ponto de partida. Tokens:

```json
{
  "name": "Meu tema", "extends": "Grafite", "dark": true,
  "bg": "#0e1411", "surface": "#131b17", "surface2": "#1a241f", "elevated": "#202c26",
  "border": "#2a3832", "text": "#e4efe8", "muted": "#87a092",
  "accent": "#8fd19e", "accent2": "#c9e4a5", "on_accent": "#0b1a10", "danger": "#e88a7a",
  "radius": 14, "font": "Segoe UI", "display_font": "Palatino Linotype", "mono_font": "Consolas"
}
```

`extends` herda de qualquer tema, embutido ou público. Um `.json` com o mesmo nome de um tema embutido o
substitui. Para ir além dos tokens, veja [APARENCIA.md](APARENCIA.md).
