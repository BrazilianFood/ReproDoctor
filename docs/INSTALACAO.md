# Instalação, executável e ícone

## Jeito mais simples: o executável

Baixe `ReproDoctor-<versão>-windows.zip` na página de
[Releases](https://github.com/BrazilianFood/ReproDoctor/releases), extraia e abra `ReproDoctor.exe`.
Não precisa de Python.

Para aparecer na **busca do Windows** e ganhar um **ícone na Área de Trabalho**, rode a partir do
código-fonte:

```bash
python tools/install.py               # copia para %LOCALAPPDATA%\Programs\ReproDoctor e cria atalhos
python tools/install.py --no-desktop  # sem atalho na Área de Trabalho
python tools/install.py --uninstall   # remove programa e atalhos (mantém suas configurações)
```

Não precisa de administrador. Os atalhos vão para o Menu Iniciar (é o que o Windows indexa na busca) e
para a Área de Trabalho. Suas preferências, atalhos e temas ficam em `%APPDATA%\ReproDoctor` e nunca são
apagados por instalar, atualizar ou desinstalar.

> **Por que o antigo `.bat` sumiu da busca?** A busca do Windows mostra programas do Menu Iniciar, e um
> `.bat` numa pasta de projeto nunca esteve lá. O instalador resolve isso com um atalho de verdade,
> com ícone, nome e descrição.

## Formatos: instale o VLC (recomendado)

Com o [VLC 64 bits](https://www.videolan.org) instalado, o ReproDoctor usa o libVLC e abre praticamente
tudo (MKV, AVI, FLAC, OGG, OPUS, APE…). Sem ele, usa o Windows Media Foundation (MP3, MP4, M4B, M4A, AAC,
WAV, WMA, WMV, FLAC, MOV). A barra de status mostra o motor em uso.

## Rodando a partir do código

```bash
pip install -r requirements.txt
python main.py [arquivos | pastas | playlists | URLs]
```

`ReproDoctor.bat` continua funcionando para quem prefere.

## Gerando o executável

```bash
python -m venv build/venv
build\venv\Scripts\python -m pip install PyQt5==5.15.11 python-vlc pyinstaller
build\venv\Scripts\python tools/build_exe.py            # dist/ReproDoctor/ReproDoctor.exe (abre rápido)
build\venv\Scripts\python tools/build_exe.py --onefile  # um único .exe (abre mais devagar)
```

O `build_exe.py`:

1. Redesenha o ícone (`tools/make_icon.py` → `assets/reprodoctor.ico`, de 16 a 256 px).
2. Regenera a documentação e o Dicionário Atômico (`tools/gen_docs.py`), que falha se algum comando,
   configuração ou tema estiver sem descrição, ou se o dicionário não for conforme.
3. Gera o `.exe` com ícone, versão e descrição embutidos, mais as pastas `docs/`, `examples/` e `assets/`.

> Use um ambiente virtual: um pacote obsoleto `pathlib` no Python global (comum em máquinas antigas)
> impede o PyInstaller de rodar.

## O ícone

O ícone é a marca do ReproDoctor, desenhada em código (`icons.brand_mark`): um ladrilho de grafite, um
disco de ouro velho com o triângulo de play e um pulso, o "Doctor". O mesmo desenho vira o ícone do
`.exe`, da janela, da bandeja e dos atalhos. Para mudá-lo, edite `brand_mark` e rode
`python tools/make_icon.py`.

## Autoteste

```bash
ReproDoctor.exe --selftest "C:\caminho\livro.m4b" --report relatorio.json
```

Toca a mídia por cerca de 4 s, sem som, e grava em JSON: versão, se está empacotado, motor, estado,
duração, posição, velocidade, capítulos, comandos, atalhos e temas. É útil para validar uma instalação
nova.

## Modo portátil

Crie um arquivo vazio `portable.txt` ao lado do `ReproDoctor.exe` (ou do `main.py`). Tudo passa a morar
em `./userdata`, o que permite levar o player num pendrive. A variável `REPRODOCTOR_HOME` aponta para
qualquer outra pasta.
