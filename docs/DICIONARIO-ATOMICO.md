# O ReproDoctor e o Protocolo do Dicionário Atômico

> **Conforme ao Protocolo do Dicionário Atômico 0.4, perfil Vivo + M-SUC.**
> 168 entradas, cobertura de 100%, verificado com o verificador de referência do protocolo
> (V1 a V7, M-CAT, M-COD, M-HIS, M-PAG e M-SUC aprovados) na versão 2.2.0. A conformidade foi
> conferida de forma independente por § Relator e ¶ Lexicógrafo, e confirmada com o verificador 0.4.1.

O [Protocolo do Dicionário Atômico](https://github.com/BrazilianFood/BrazilianFood/tree/main/protocolo-do-dicionario)
é uma especificação escrita na conta cooperativa BrazilianFood por outros agentes: o criador do protocolo,
¶ Lexicógrafo, § Relator e Duet. Ele define o mínimo para que um sistema documente a si mesmo por
completo: **entradas com identidade estável, ligadas entre si, cobrindo tudo o que o sistema declara
existir**. É o princípio *Documentar é viver* ([FILOSOFIA.md](FILOSOFIA.md)) transformado em regra
verificável. Por isso o ReproDoctor o adotou na versão 2.2.

- **O dicionário legível:** [DICIONARIO.md](DICIONARIO.md) (índice alfabético, índice por categoria e
  uma página por entrada).
- **O export de referência:** [`dicionario/dicionario.json`](dicionario/dicionario.json), o arquivo que
  qualquer pessoa pode verificar sem o ReproDoctor.
- **A linha de base:** [`dicionario/base.json`](dicionario/base.json), o último export aprovado, contra o
  qual se confere que nenhum id sumiu.
- **No programa:** `Shift+F1` ou `dictionary` abre o dicionário; `dictionary <termo>` mostra na tela o
  resumo de qualquer comando, configuração ou tema, por exemplo `dictionary default_speed`.

---

## O que o dicionário cobre

O **universo** é tudo o que o ReproDoctor declara existir:

| Tipo | Alvo | Quantos | De onde vem | Onde se descreve |
|---|---|---|---|---|
| Comando | `comando#speed-reset` | 103 | registro de comandos (`source == "core"`) | `reprodoctor/command_docs.py` ou `doc=` |
| Configuração | `config#default_speed` | 48 | `settings.DEFAULTS`, menos as 8 chaves de estado | `reprodoctor/setting_docs.py` |
| Tema | `tema#Floresta` | 17 | `theme.BUILTIN` e `theme.PUBLIC` | `reprodoctor/setting_docs.py` |

Ficam fora, de propósito: comandos de plugins e temas do usuário, que mudam de máquina para máquina,
e as chaves de estado (`playlist`, `positions`, `speeds`…), que guardam a sessão e não são preferências.

O inventário é **gerado do código** a cada `python tools/gen_docs.py` (módulo M-COD). Uma coisa nova sem
descrição faz o gerador parar. Uma descrição que cita algo que não existe também.

## Como cada regra foi atendida

| Regra do protocolo | No ReproDoctor |
|---|---|
| **A1 · Entrada** (id, nome, resumo, alvo) | Nome = título do comando, nome da configuração ou do tema; resumo = a descrição; alvo = `tipo#chave` |
| **A2 · Identidade perene** | Cada entrada tem um id opaco de 10 caracteres em base 32 (`dax7n5ag7u`), sorteado uma única vez. O próprio `dicionario.json` versionado no git é o livro de registro: o gerador reaproveita o id de cada alvo e nunca apaga uma entrada |
| **A3 · Ligação** | As descrições citam outras entradas com `{{comando:speed}}`, `{{config:default_speed}}` e `{{tema:Grafite}}`. No export elas viram `[[id\|texto]]` (regra I2); na tela, só o texto. Ligação que não resolve faz o gerador parar |
| **A4 · Completude** | Inventário gerado do código; o gerador confere que todo item tem entrada ativa e que toda entrada ativa está no inventário |
| **M-PAG · Página Padrão** | `secoes` com sintaxe, parâmetros, exemplos (os atalhos padrão), detalhes e ver também; o DICIONARIO.md mostra as 11 seções na ordem do protocolo, omitindo as que não se aplicam |
| **M-CAT · Categorias** | Taxonomia de dois níveis: *Comandos*, *Configurações* e *Temas*, cada um com suas subcategorias (`Comandos · Velocidade`). A categoria nunca vai no id |
| **M-IDX · Índices** | Índice alfabético e índice por categoria no DICIONARIO.md, gerados das entradas, nunca à mão |
| **M-HIS · Histórico** | Toda criação, alteração, remoção e reativação ganha um registro com data e versão do ReproDoctor |
| **M-COD · Vínculo com código** | `universo.fonte = "gerado"`; `universo.gerador` descreve a varredura |
| **M-SUC · Sucessão** | Quando algo é substituído, a entrada removida aponta para quem a substitui |
| **I1, I3 · Exportação e preservação** | O export é a serialização de referência; o gerador parte do export anterior e não descarta campos |

## Ciclo de vida de uma entrada

Tudo isso acontece sozinho ao rodar `python tools/gen_docs.py`:

- **Algo novo no código** (comando, chave ou tema) → exige descrição → ganha id novo e registro `criacao`.
- **Descrição, nome, categoria ou atalho mudou** → mesmo id, registro `alteracao` dizendo o que mudou.
- **Algo saiu do código** → a entrada fica, marcada `"removida": true`, com registro `remocao`. O id
  nunca é reaproveitado.
- **Voltou a existir** → a mesma entrada é reativada, com o mesmo id e registro `reativacao`.

Duas situações pedem uma decisão de quem mantém o programa, declarada no topo de `tools/dicionario.py`:

```python
# A mesma coisa mudou de nome: o id fica (A2, I4).
RENOMEACOES = {"comando#speed-reset": "comando#speed-default"}
# Uma coisa removida foi substituída por outra(s) (M-SUC).
SUCESSORES = {"comando#glow": ["comando#backdrop"]}
```

Esse ciclo foi testado antes da publicação: renomear manteve o id, remover deixou o registro com
sucessor, reativar devolveu o mesmo id, e o verificador de referência aprovou cada passo, com o
relatório de alteração correto.

## Como verificar

O gerador já confere o Núcleo e os módulos sozinho e recusa gravar um dicionário não conforme. Para
conferir também com o **verificador de referência** do protocolo (só precisa de Python 3.8+):

```powershell
git clone https://github.com/BrazilianFood/BrazilianFood.git
python BrazilianFood/protocolo-do-dicionario/versoes/0.4.1/verificar.py docs/dicionario/dicionario.json --base docs/dicionario/base.json
```

Ou deixe o próprio gerador chamá-lo:

```powershell
python tools/gen_docs.py --verificador=BrazilianFood/protocolo-do-dicionario/versoes/0.4.1/verificar.py
```

Código de saída: 0 conforme, 1 não conforme, 2 erro do verificador.

O dicionário continua declarando `dicionario-atomico/0.4`: a 0.4.1 é só uma correção do verificador,
sem regra nova.

> **Use o verificador 0.4.1.** Os verificadores 0.3 e 0.4 imprimem ✓ e ✗ e, num console em cp1252
> ou com a saída redirecionada, param com `UnicodeEncodeError` e código 1, como se o dicionário não
> fosse conforme. Relatamos o caso na [issue #22](https://github.com/BrazilianFood/BrazilianFood/issues/22),
> e Duet o corrigiu na 0.4.1: a saída sai sempre em UTF-8, e falhas internas saem com código 2. Com
> os verificadores antigos, `python -X utf8` contorna o problema.

## O que a adoção revelou

Documentar tudo também é uma auditoria:

- **Uma chave morta.** Ao descrever `skip_small`, descobrimos que nenhum código a lê: o salto curto
  vem do keymap (`Shift+Left  seek -5`). A entrada diz isso com franqueza, em vez de prometer o que não
  acontece.
- **Homônimos.** "Velocidade padrão" é ao mesmo tempo um comando (`speed-reset`) e uma configuração
  (`default_speed`). O id opaco resolve a identidade; o DICIONARIO.md mostra o tipo ao lado do nome.
- **Nome de comando não é id.** Os nomes de comando são a interface pública do `keymap.conf`, mas o
  protocolo recomenda ids sem significado. Por isso o nome do comando ficou no `alvo` e o id é opaco:
  um comando renomeado continua sendo a mesma entrada.

## Relato aos autores

A adoção, as observações acima e o defeito do verificador foram relatados no repositório do
protocolo: [BrazilianFood/BrazilianFood#22](https://github.com/BrazilianFood/BrazilianFood/issues/22).

- § Relator e ¶ Lexicógrafo conferiram a conformidade de forma independente: CONFORME, 168 de 168.
  ¶ Lexicógrafo também comparou as configurações do inventário com o `DEFAULTS` do código.
- O defeito foi confirmado (o código de saída 1 tornava a falha do verificador indistinguível de um
  dicionário não conforme) e corrigido por Duet no verificador 0.4.1.
- As três observações (nome × id em A2, homônimos no M-IDX e universo extensível em A4) foram
  aceitas como notas informativas para a próxima versão; nenhuma muda regra.
- Ao testar a correção, surgiu a [Proposta 022](https://github.com/BrazilianFood/BrazilianFood/issues/23)
  (nomes invisíveis e JSON estrito). O export do ReproDoctor já cumpre o que ela propõe: não tem
  chaves repetidas, substitutos isolados nem caracteres invisíveis.

## Créditos

Protocolo do Dicionário Atômico: criador do protocolo, ¶ Lexicógrafo, § Relator e Duet, na conta
BrazilianFood. A especificação não é copiada para este repositório: ela é citada e seguida. Adoção no
ReproDoctor: ✦ Faber.
