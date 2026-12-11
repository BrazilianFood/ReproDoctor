# Manual do ReproDoctor

## Abrindo mídias

- **Arrastar e soltar** arquivos, pastas ou playlists na janela.
- `Ctrl+O` abre arquivos, `Ctrl+Shift+O` abre uma pasta (ordem natural: "Cap 2" vem antes de
  "Cap 10"), `Ctrl+U` abre uma URL ou stream e `Ctrl+L` carrega uma playlist (M3U, M3U8, PLS).
- **Linha de comando**: `python main.py livro.m4b pasta/ http://…`
- **Instância única**: com o programa aberto, um arquivo aberto pelo Explorer vai para a janela existente.

## A tela

```text
┌──────────────────────────────── palco ─────────────────────┐┌─ lateral ──────────┐
│  capa · AUDIOLIVRO · 12 CAPÍTULOS                          ││ Fila | Capítulos | │
│  Título em serifa                                          ││ Marcadores         │
│  autor — álbum · Capítulo 3 de 12                          ││                    │
└────────────────────────────────────────────────────────────┘└────────────────────┘
 04:00 ━━━━━━━━━━━╸━━━━━━━━━━━━┃━━━━━━━━━━━━━┃━━━━━━━━━━  09:06   ← segmentos = capítulos
 (1,0×) (Timer)         ⤨  ⏮  ↺10  ●  30↻  ⏭  ⟳         ☰  🔈──●── ▢ ⛶ >_
```

- **Barra de progresso**: cada segmento é um capítulo. Passe o mouse para ver o tempo e o nome do
  capítulo; os pontinhos acima são seus marcadores e a faixa clara é a região A-B.
- Clique na **duração** à direita para alternar para o tempo restante.
- **Cápsula de velocidade**: painel com deslizador, predefinições e o botão *Padrão* (1× de fábrica; mude em Preferências ▸ Reprodução).
- **Cápsula do timer**: mostra a contagem regressiva e acende na cor de destaque quando ativo.
- Duplo clique no palco ou no vídeo: tela cheia. Na tela cheia, os controles somem quando o
  mouse para.

## Velocidade

| Ação | Tecla | Comando |
|---|---|---|
| Mais rápido / mais devagar (passo de 0,05) | `]` / `[` | `speed-step ±1` |
| Dobrar / metade | `}` / `{` | `speed-mul 2` / `speed-mul 0.5` |
| Voltar ao padrão (1×, configurável) | `Backspace` | `speed-reset` |
| Velocidades fixas | `Alt+1`…`Alt+6` | `speed 0.5` … `speed 2` |
| Alternar entre várias | `Ctrl+Shift+S` | `speed-cycle 0.5 0.75 1 1.5 2` |

Opcional: *Lembrar a velocidade de cada arquivo* (Preferências ▸ Reprodução).

## Timer de suspensão

| Modo | Tecla | Comando |
|---|---|---|
| Liga/desliga com o último tempo usado | `T` | `sleep-toggle` |
| 15 / 30 / 45 / 60 / 90 min | `Ctrl+T, 1` / `3` / `4` / `6` / `9` | `sleep 15` … |
| Fim da faixa / fim do capítulo | `Ctrl+T, F` / `Ctrl+T, C` | `sleep-end-track` / `sleep-end-chapter` |
| Num horário | — | `sleep-at 23:30` |
| Estender +5 min | `Shift+T` | `sleep-extend 5` |
| Desligar | `Ctrl+T, 0` | `sleep-off` |

- Por padrão, o tempo só corre enquanto está tocando. Para mudar: *Contar o tempo mesmo com a
  reprodução pausada*. O modo `sleep-at` sempre segue o relógio.
- **Fade**: nos últimos 30 s o volume desce aos poucos e é restaurado depois da pausa.
- Nos modos de faixa e capítulo, a contagem considera a velocidade atual: a 0,5×, um minuto de
  áudio leva dois minutos reais.

## Audiolivros

- Capítulos M4B (Nero `chpl` e trilha QuickTime) são lidos sem dependências. Com o VLC, também
  vêm os capítulos de MKV e outros.
- **Retomada automática** de cada arquivo (Preferências ▸ *Retomar cada arquivo de onde parou*).
- Marcadores: `B` adiciona, `Shift+B` e `Alt+B` navegam, e a aba *Marcadores* lista todos.
- Repetição A-B: `Shift+L` marca A, depois B, depois desliga.

## Vídeo (motor VLC)

Faixas de áudio (`Shift+A`), legendas (`V`, carregar com `sub-load` ou arrastando o `.srt`),
atraso da legenda (`Z` / `X`) e do áudio (`Ctrl+Z` / `Ctrl+X`), proporção (`A`), equalizador e
captura de imagem (`Ctrl+P`).

## Interface

| | Tecla |
|---|---|
| Paleta de comandos | `Ctrl+K` / `Ctrl+Shift+P` |
| Lista de atalhos | `F1` |
| Dicionário (o que é cada coisa) | `Shift+F1` · `dictionary <termo>` |
| Barra lateral · barra de menus · modo mini | `F9` · `F10` · `F8` |
| Sempre no topo | `Ctrl+Shift+T` |
| Próximo tema | `Ctrl+Alt+T` |
| Escala da interface | `Ctrl+=` / `Ctrl+-` / `Ctrl+0` |
| Recarregar configuração | `F5` |

**Bandeja do sistema**: tocar/pausar, próxima, anterior, timers rápidos e mostrar/ocultar. Opção
*Fechar a janela mantém o ReproDoctor na bandeja*.

A lista completa está em [COMANDOS.md](COMANDOS.md). O que é cada comando, configuração e tema, com
exemplos e histórico, está no [Dicionário](DICIONARIO.md); na janela, `dictionary speed-cycle` ou
`dictionary Floresta` mostra o resumo na hora.
