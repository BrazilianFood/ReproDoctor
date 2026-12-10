<div align="center">

# ReproDoctor

**Reprodutor de áudio, vídeo e audiolivros em que quem manda é você.**

*Poder total a quem usa · o máximo de recursos · tudo é um comando*

[Página interativa](https://brazilianfood.github.io/ReproDoctor/) · [Manual](docs/MANUAL.md) · [Comandos](docs/COMANDOS.md) ·
[Personalização](docs/PERSONALIZACAO.md) · [Arquitetura](docs/ARQUITETURA.md) · [Briefing](docs/PROMPT.md)

</div>

---

## Em 30 segundos

```bash
pip install -r requirements.txt
python main.py                 # ou dois cliques em ReproDoctor.bat
```

- **Toca de tudo.** Com o VLC (64 bits) instalado, usa o libVLC e abre praticamente qualquer formato.
  Sem ele, usa o Windows Media Foundation. **MP3, MP4 e M4B funcionam nos dois.**
- **Velocidade começa em 0,5×**, ajustável de 0,25× a 4× com o tom da voz preservado.
- **Timer de suspensão**: por minutos, num horário (`sleep-at 23:30`), ao fim da faixa ou do
  capítulo, com o volume diminuindo aos poucos.
- **Audiolivros de verdade**: capítulos M4B, barra de progresso segmentada, capa, retomada
  automática, marcadores e repetição A-B.

## A ideia central: tudo é um comando

Cada botão, menu e tecla executa uma **linha de comando**, como as do mpv ou o M-x do Emacs:

```text
seek -10                      speed 1.25                  sleep 30
seek-to 50%                   speed-cycle 0.5 1 1.5 2     sleep-at 23:30
theme Marfim                  bind F12 "speed 2; osd Turbo"
```

Com isso você consegue:

- **Atalhos ilimitados.** Qualquer tecla executa qualquer comando, com argumentos, em sequência
  (`;`) ou por acordes (`Ctrl+T, 3`).
- **Três jeitos de editar.** O `keymap.conf` em texto puro, um editor visual com detecção de
  conflitos, ou o comando `bind` na paleta.
- **Paleta de comandos** (`Ctrl+K`) com busca aproximada. Digite `speed 1.3` e pressione Enter.
- **Macros** prontas. `Ctrl+Alt+N`, por exemplo, executa `speed 0.75; volume 50; sleep 20; osd "Modo noite"`.

## Feito para ser seu

| Camada | Como mudar |
|---|---|
| Atalhos | `keymap.conf` (texto) · editor visual · `bind` / `unbind` |
| Aparência | 5 temas · temas JSON seus · cor de destaque · escala · fontes · `user.qss` |
| Comportamento | Preferências · `settings.json` · comando `set <chave> <valor>` |
| Recursos novos | Plugins Python com `setup(api)`, comandos e eventos |
| Instalação | Modo portátil: crie `portable.txt` ao lado do `main.py` |

Exemplos prontos em [`examples/`](examples/): um plugin de audiolivro que volta 30 s quando o
timer pausa, um plugin mínimo e o tema *Floresta*.

## Estrutura

```text
main.py                    ponto de entrada
reprodoctor/
  commands.py              registro de comandos e linguagem de linhas
  keymap.py                keymap.conf: o tesouro escondido à vista de todos
  theme.py                 temas como dados → QSS
  icons.py                 ícones vetoriais desenhados em código
  plugins.py               carregador e API de plugins
  engines.py               libVLC e Windows Media Foundation
  mp4meta.py               capítulos, capa e tags de MP4/M4B (sem dependências)
  ui/                      janela, paleta, editor de atalhos, preferências, widgets
docs/                      manual, referência, personalização, arquitetura, página interativa
examples/                  plugins e temas de exemplo
tools/gen_docs.py          gera a referência de comandos a partir do código
```

## Autoria

Criado por **Faber**, a identidade do agente Claude Opus 5.5 (Anthropic) neste projeto.
Veja [AUTHORS.md](AUTHORS.md). Quer deixar sua marca? Assine o [MURAL.md](MURAL.md).

Licença [MIT](LICENSE).
