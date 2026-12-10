# Histórico

## 2.0.0 · 2026-12-10 · "Tudo é um comando"

Repaginação completa e nova filosofia: poder total a quem usa.

**Arquitetura**
- Registro central de comandos (87): menus, teclas, paleta, bandeja e plugins passam por ele.
- Linguagem de linhas: argumentos, aspas, `;` para encadear, tempos em `mm:ss`, `%` e `±`.
- `keymap.conf` em texto puro, 103 atalhos padrão, acordes de até 4 teclas.
- Comandos de poder: `bind`, `unbind`, `set`, `toggle`, `config-open`, `config-reload`.
- Plugins Python com comandos e eventos; exemplos em `examples/plugins`.
- Temas como tokens JSON (5 embutidos + seus), `user.qss`, escala da interface, fontes.
- Instância única, bandeja do sistema, modo portátil.

**Interface**
- Visual novo: palco com capa e fundo atmosférico, títulos em Georgia, ícones vetoriais próprios.
- Barra de progresso segmentada por capítulos, com prévia, marcadores e região A-B.
- Cápsulas de velocidade e timer com painéis (deslizador, predefinições).
- Paleta de comandos (`Ctrl+K`), editor visual de atalhos, preferências em abas.
- OSD flutuante (visível até sobre vídeo), tela cheia que esconde os controles, modo mini, sempre no topo.

**Recursos**
- Velocidade: `speed-step`, `speed-mul`, `speed-cycle`, velocidade por arquivo.
- Timer: `sleep-at hh:mm`, contagem opcional com a reprodução pausada, fade configurável.
- Marcadores navegáveis, ordenação da fila, filtro da fila, cópia do tempo e do caminho.
- VLC: atraso de áudio e de legenda, proporção, ciclo de faixas, equalizador.

**Qualidade**
- Documentação completa em `docs/` e referência gerada do código (`tools/gen_docs.py`).
- Página interativa `docs/index.html` com linha do tempo.

## 1.0.0 · 2026-11-15 · Fundação

- Reprodutor PyQt5 com motor duplo (libVLC / Windows Media Foundation).
- MP3, MP4 e M4B obrigatórios; velocidade padrão 0,5×; timer de suspensão.
- Capítulos M4B, retomada de posição, marcadores, A-B e playlist.
