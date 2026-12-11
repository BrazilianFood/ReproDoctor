# Personalização: poder total

Tudo o que é seu mora numa pasta só, que abre com `config-open folder`:

```text
%APPDATA%\ReproDoctor\          (ou ./userdata no modo portátil)
  keymap.conf      seus atalhos, em texto puro
  settings.json    todas as preferências
  user.qss         CSS do Qt, aplicado por último
  themes\*.json    seus temas
  plugins\*.py     seus plugins
  plugins.log      saída dos plugins
```

**Modo portátil**: crie um arquivo vazio `portable.txt` ao lado do `main.py`. A variável
`REPRODOCTOR_HOME` aponta para qualquer outra pasta e vence ambos.

Depois de editar qualquer arquivo: **F5** (`config-reload`).

---

## 1. Atalhos: `keymap.conf`

```text
TECLA  <2+ espaços ou TAB>  COMANDO [ARGS] [; OUTRO COMANDO ...]

Space                    play-pause
Ctrl+T, 3                sleep 30
Ctrl+Alt+N               speed 0.75; volume 50; sleep 20; osd "Modo noite"
F12                      seek-to 0; speed-reset; play
```

- **Teclas**: nomes do Qt (`Ctrl+Shift+Left`, `PgDown`, `Media Next`, `F13`…). Acordes de até 4
  teclas separados por vírgula.
- Um comando pode ter **quantas teclas você quiser**. Se uma tecla aparece duas vezes, a última vence.
- Sem editar o arquivo: `bind <tecla> <comando...>` e `unbind <tecla>` na paleta, ou
  Ferramentas ▸ *Editor de atalhos* (grava teclas, detecta conflitos e valida comandos).
- `Restaurar padrões` no editor volta ao keymap de fábrica.

## 2. Preferências: `settings.json` e `set`

Qualquer chave pode ser alterada em tempo real: `set skip_back 15`, `set speed_presets [0.5,1,2]`,
`toggle osd`. Todas as 48 chaves, com valores aceitos, padrão e exemplos, estão no
[Dicionário](DICIONARIO.md#índice-por-categoria); `dictionary <chave>` mostra a descrição na janela.

| Chave | Padrão | Efeito |
|---|---|---|
| `default_speed` | `1.0` | Velocidade inicial e de `speed-reset` (era 0,5 até a 2.0) |
| `speed_step` | `0.05` | Passo de `speed-step` |
| `speed_presets` | `[0.5 … 3.0]` | Chips do painel e `speed-cycle` sem argumentos |
| `remember_speed_per_file` | `false` | Lembra a velocidade por arquivo |
| `skip_back` / `skip_forward` | `10` / `30` | Saltos (os ícones mostram o número) |
| `volume_step` | `5` | Passo de `volume-step` |
| `resume` | `true` | Retoma cada arquivo de onde parou |
| `sleep_presets` | `[5 … 120]` | Chips do timer |
| `sleep_fade`, `sleep_fade_seconds` | `true`, `30` | Fade antes de pausar |
| `sleep_counts_while_paused` | `false` | Timer corre mesmo pausado |
| `theme`, `accent` | `"Grafite"`, `""` | Tema e cor de destaque (`#rrggbb`) |
| `ui_scale` | `1.0` | Escala de fontes |
| `font_family`, `display_font` | `""` | Fonte da interface / dos títulos |
| `osd`, `osd_ms` | `true`, `1300` | Mensagens flutuantes |
| `show_menubar`, `sidebar_visible` | `true` | Partes da janela |
| `tray`, `close_to_tray` | `true`, `false` | Bandeja do sistema |
| `single_instance` | `true` | Arquivos abertos vão para a janela existente |
| `engine` | `"auto"` | `auto`, `vlc` ou `qt` |
| `plugins_enabled` | `true` | Carregar plugins |
| `accent2`, `backdrop`, `density`, `radius`… | — | Aparência avançada: tabela completa em [APARENCIA.md](APARENCIA.md) |

Plugins podem guardar suas próprias chaves no mesmo arquivo.

## 3. Temas

> Guia completo, com os 11 temas públicos, créditos e o importador de VS Code, base16 e Windows Terminal: [TEMAS.md](TEMAS.md).

Da casa: **Grafite** (ouro velho), **Meia-noite**, **Marfim** (claro), **Sépia**, **OLED** e **Floresta**.
Públicos: Dracula, Nord, Gruvbox, Solarized (escuro e claro), Catppuccin (Mocha e Latte), Tokyo Night, One Dark, Rosé Pine e Everforest.

```json
{
  "name": "Floresta",
  "extends": "Grafite",
  "bg": "#0e1411", "surface": "#131b17", "surface2": "#1a241f", "elevated": "#202c26",
  "border": "#2a3832", "text": "#e4efe8", "muted": "#87a092",
  "accent": "#8fd19e", "on_accent": "#0b1a10",
  "radius": 14, "display_font": "Palatino Linotype, Georgia, serif"
}
```

`theme-export` grava o tema atual como ponto de partida. Os tokens são `bg surface surface2
elevated border text muted accent on_accent danger radius font display_font mono_font dark`.
Os ícones vetoriais se tingem sozinhos.

## 4. `user.qss`

Para o que nenhum token cobre. Nomes úteis: `#Sidebar #Transport #Pill #Segment #Chip #Primary
#Palette #Card`, `QLabel#Display` (títulos em serifa) e `QLabel#Mono`.

```css
QToolButton#Pill { border-radius: 4px; }
QListWidget::item { padding: 12px; }
```

## 5. Plugins

```python
# %APPDATA%\ReproDoctor\plugins\meu_plugin.py
def setup(api):
    @api.command("pomodoro", "Pomodoro de leitura", "Plugins", args="[minutos]")
    def pomodoro(args):
        mins = int(args[0]) if args else 25
        api.run(f"sleep {mins}; osd 'Foco por {mins} min'")

    api.on("sleep-fired", lambda: api.run("seek -30"))
```

| API | |
|---|---|
| `api.command(id, título, categoria, args, doc)` | Decorador: registra um comando (aparece na paleta, no editor e no keymap) |
| `api.run(linha)` | Executa linhas de comando |
| `api.on(evento, fn)` | `track-changed(path)`, `state-changed(estado)`, `speed-changed(v)`, `sleep-fired()`, `end-reached(path)`, `command(linha)` |
| `api.osd(texto, ícone)` | Mensagem flutuante |
| `api.settings` | Preferências (persistidas) |
| `api.window`, `api.engine` | Acesso total ao programa |
| `api.log(texto)` | Escreve em `plugins.log` |

Arquivos começados com `_` são ignorados. Um plugin com erro nunca derruba o player: o erro vai
para o `plugins.log` e aparece com ✕ em Ferramentas ▸ Plugins.

> **Segurança**: plugins são código Python com o mesmo poder que você. Instale apenas o que você
> leu ou em que confia.
