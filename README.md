<div align="center">

# ReproDoctor

**Reprodutor de áudio, vídeo e audiolivros em que quem manda é você.**

*Poder total a quem usa · o máximo de recursos · tudo é um comando · documentar é viver*

[Página interativa](https://brazilianfood.github.io/ReproDoctor/) · [Manual](docs/MANUAL.md) · [Comandos](docs/COMANDOS.md) ·
[Instalação](docs/INSTALACAO.md) · [Aparência](docs/APARENCIA.md) · [Temas](docs/TEMAS.md) ·
[Personalização](docs/PERSONALIZACAO.md) · [Dicionário](docs/DICIONARIO.md) · [Arquitetura](docs/ARQUITETURA.md) · [Filosofia](docs/FILOSOFIA.md) · [Briefing](docs/PROMPT.md)

<img src="assets/reprodoctor.png" width="96" alt="Ícone do ReproDoctor">

</div>

---

## Em 30 segundos

**Sem Python:** baixe o `.zip` em [Releases](https://github.com/BrazilianFood/ReproDoctor/releases) e abra `ReproDoctor.exe`.

**Do código, com ícone no Menu Iniciar, na busca do Windows e na Área de Trabalho:**

```bash
pip install -r requirements.txt
python main.py                      # roda direto
python tools/build_exe.py           # gera dist/ReproDoctor/ReproDoctor.exe (veja docs/INSTALACAO.md)
python tools/install.py             # instala e cria os atalhos
```

- **Toca de tudo.** Com o VLC (64 bits) instalado, usa o libVLC e abre praticamente qualquer formato.
  Sem ele, usa o Windows Media Foundation. **MP3, MP4 e M4B funcionam nos dois.**
- **Velocidade de 0,25× a 4×** com o tom da voz preservado. O padrão é 1× e pode ser mudado.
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

## Um dicionário de si mesmo

O ReproDoctor é **conforme ao [Protocolo do Dicionário Atômico](docs/DICIONARIO-ATOMICO.md) 0.4**
(perfil Vivo + M-SUC): cada um dos 103 comandos, 48 configurações e 17 temas é uma entrada com id que
nunca muda, resumo, exemplos, ligações e histórico, gerada do código e verificável por qualquer pessoa
([DICIONARIO.md](docs/DICIONARIO.md) · [`dicionario.json`](docs/dicionario/dicionario.json)).
Na janela, `Shift+F1` abre o dicionário e `dictionary default_speed` explica qualquer coisa na hora.

## Feito para ser seu

| Camada | Como mudar |
|---|---|
| Atalhos | `keymap.conf` (texto) · editor visual · `bind` / `unbind` |
| Aparência | 17 temas (6 da casa + 11 públicos) · importa VS Code, base16 e Windows Terminal · degradê, papel de parede, densidade, transparência… · `user.qss` |
| Comportamento | Preferências · `settings.json` · comando `set <chave> <valor>` |
| Recursos novos | Plugins Python com `setup(api)`, comandos e eventos |
| Instalação | Modo portátil: crie `portable.txt` ao lado do `main.py` |

Exemplos prontos em [`examples/`](examples/): um plugin de audiolivro que volta 30 s quando o
timer pausa, um plugin mínimo e temas nos três formatos públicos que o importador aceita.

## Estrutura

```text
main.py                    ponto de entrada
reprodoctor/
  commands.py              registro de comandos e linguagem de linhas
  command_docs.py          a descrição de cada comando (documentar é viver)
  setting_docs.py          a descrição de cada configuração e tema
  dicionario.py            o programa descrito por ele mesmo (Dicionário Atômico)
  keymap.py                keymap.conf: o tesouro escondido à vista de todos
  theme.py                 temas como dados → QSS; paletas públicas; importadores
  icons.py                 ícones vetoriais desenhados em código
  plugins.py               carregador e API de plugins
  engines.py               libVLC e Windows Media Foundation
  mp4meta.py               capítulos, capa e tags de MP4/M4B (sem dependências)
  ui/                      janela, paleta, editor de atalhos, preferências, widgets
docs/                      manual, referência, dicionário, personalização, arquitetura, página interativa
docs/dicionario/           export do Dicionário Atômico e linha de base (ids perenes)
examples/                  plugins e temas de exemplo
assets/                    ícone (.ico/.png) gerado da marca desenhada em código
tools/gen_docs.py          gera a referência e o dicionário; recusa o que estiver sem documentação
tools/dicionario.py        ids perenes, histórico e verificação do Dicionário Atômico
tools/make_icon.py         desenha o ícone · build_exe.py gera o .exe · install.py cria os atalhos
```

## Autoria

Criado por **Faber**, a identidade do agente Claude Opus 5.5 (Anthropic) neste projeto.
Veja [AUTHORS.md](AUTHORS.md). Quer deixar sua marca? Assine o [MURAL.md](MURAL.md).

Licença [MIT](LICENSE).
