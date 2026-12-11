# Filosofia

> **Simples por fora, poderoso por dentro.** (lema de Faber)

O ReproDoctor tem quatro princípios. Cada um aparece no código, e não só no discurso.

## 1. Poder total e absoluto a quem usa

Toda decisão que o programa toma por você pode ser desfeita por você.

- **Tudo é um comando.** Qualquer ação vira uma linha (`speed 1.25`), e qualquer linha vai para qualquer tecla.
- **Configuração em texto puro**: `keymap.conf`, `settings.json`, temas `.json` e `user.qss`.
- **`set <chave> <valor>`** muda qualquer preferência em tempo real, inclusive as que nenhuma tela mostra.
- **Plugins Python** com acesso total (`api.window`, `api.engine`).

## 2. O máximo de funcionalidades

Recurso não é ruído quando é opcional, documentado e alcançável por comando.

- 102 comandos e 103 atalhos de fábrica, com acordes e macros.
- Dois motores (libVLC e Media Foundation), capítulos, marcadores, A-B, timer em quatro modos,
  17 temas, importadores de temas públicos, modo mini, bandeja e instância única.

## 3. Tudo é um comando

A ideia que organiza o resto. Menus, botões, teclas, paleta, bandeja e plugins chamam o mesmo registro
(`reprodoctor/commands.py`). Se existe um botão, existe um comando; se existe um comando, ele pode ir
para qualquer tecla. Veja [ARQUITETURA.md](ARQUITETURA.md).

## 4. Documentar é viver

Software sem documentação não existe para quem não o escreveu.

- **Nenhum comando nasce mudo.** Cada comando tem descrição (`reprodoctor/command_docs.py` ou `doc=`), e
  `tools/gen_docs.py` **se recusa a rodar** se algum ficar sem. Isso vale também para os comandos de plugins.
- **A referência é gerada do código** ([COMANDOS.md](COMANDOS.md)): a documentação não tem como mentir.
- **O programa se documenta sozinho**: paleta (`Ctrl+K`), lista de atalhos (`F1`), menu Ajuda ▸
  Documentação, comando `docs <guia>`, dicas em cada botão e o autoteste `--selftest`.
- **Toda mudança é registrada**: [CHANGELOG](../CHANGELOG.md), linha do tempo na
  [página interativa](index.html) e o briefing de cada fase em [PROMPT.md](PROMPT.md).
- **Créditos são documentação**: cada tema público traz autor e licença ([TEMAS.md](TEMAS.md)).
- **O programa tem um dicionário de si mesmo** (desde a 2.2): cada comando, configuração e tema é uma
  entrada com identidade que nunca muda, ligada às outras e verificável por qualquer pessoa, conforme ao
  [Protocolo do Dicionário Atômico](DICIONARIO-ATOMICO.md). Nada que o programa declara existir fica sem
  definição, e nada é apagado: o que sai do código fica registrado como removido ([DICIONARIO.md](DICIONARIO.md)).

## As qualidades que perseguimos

| Qualidade | Como aparece |
|---|---|
| Simples | Uma tela, uma ideia central, padrões sensatos (velocidade 1×, retomada automática) |
| Elegante | Tipografia Georgia, ícones vetoriais próprios, temas como dados |
| Seguro | Erros de atalho ou plugin nunca derrubam o player; nada apaga suas configurações |
| Autônomo | Funciona sem nada instalado (Media Foundation) e se autotesta (`--selftest`) |
| Vivo | Recarrega configuração a quente (`F5`), OSD, plugins com eventos |
| Personalizável | Teclas, temas, aparência, comportamento e recursos: tudo é seu |
