# Histórico

## 2.1.0 · 2026-12-10 · "Documentar é viver"

Nova filosofia do projeto: **documentar é viver**.

**Executável e ícone**
- Ícone próprio (`assets/reprodoctor.ico`, 16–256 px), desenhado em código e igual na janela e na bandeja.
- `tools/build_exe.py` gera o `ReproDoctor.exe` com ícone, versão e descrição embutidos (PyInstaller).
- `tools/install.py` instala sem administrador e cria atalhos no Menu Iniciar (busca do Windows) e na
  Área de Trabalho; `--uninstall` remove sem tocar nas suas configurações.
- `ReproDoctor.exe --selftest <mídia> --report <json>` valida uma instalação.

**Reprodução**
- A **velocidade padrão passa a 1×**. Preferências antigas com 0,5× de fábrica migram sozinhas
  (`settings_version`); quem escolheu outro valor o mantém.

**Aparência**
- Tema **Floresta** passa a ser embutido.
- **11 aparências públicas** com crédito e licença: Dracula, Nord, Gruvbox, Solarized (escuro e claro),
  Catppuccin (Mocha e Latte), Tokyo Night, One Dark, Rosé Pine e Everforest.
- **Importador de temas públicos**: VS Code (.json com comentários), base16/base24 (.yaml) e Windows
  Terminal (.json) → `theme-import`.
- **Aparência avançada**, com comandos, menu Exibir ▸ Aparência e Preferências: segunda cor com degradê
  (`accent2`), fundo do palco (capa, brilho, papel de parede ou liso), desfoque, opacidade e brilho,
  densidade, arredondamento, traço dos ícones, escala dos títulos, tamanho da capa, transparência da
  janela, estilo e altura da barra; `appearance-reset`.
- Menus e Preferências agrupam os temas em *ReproDoctor*, *Públicos* e *Seus temas*.

**Documentação**
- Novos guias: FILOSOFIA, INSTALACAO, TEMAS e APARENCIA; comando `docs <guia>` e menu Ajuda ▸ Documentação.
- Todos os 102 comandos documentados (`command_docs.py`); `gen_docs.py` recusa comandos sem descrição.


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
