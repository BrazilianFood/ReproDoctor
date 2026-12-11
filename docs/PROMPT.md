# O briefing, em versão profissional

Os pedidos que deram origem ao ReproDoctor, reescritos como especificação.
Nenhum requisito foi removido; os originais estão ao final, preservados.

---

## Briefing 1 · Fundação (15/11/2026)

**Objetivo.** Desenvolver um reprodutor de mídia para desktop.

**Requisitos de formato**
1. Suportar o conjunto de formatos de áudio e vídeo que os principais reprodutores do mercado oferecem.
2. **Obrigatório:** MP3, MP4 e M4B (audiolivro).

**Requisitos funcionais**
1. Oferecer um conjunto amplo de recursos de reprodução.
2. **Obrigatório: gerenciador de velocidade**, com **0,5× como valor padrão**.
3. **Obrigatório: timer de suspensão.**

---

## Briefing 2 · Repaginação e filosofia (10/12/2026)

**Papel.** Atue como designer de produto e engenheiro de software sênior, com autonomia
de ponta a ponta, sobre o projeto ReproDoctor existente.

**Diagnóstico.** A interface atual está aquém do esperado. Faça uma revisão visual completa
e adote uma linguagem estética **elegante**.

**Princípios do produto** — devem orientar cada decisão e ficar evidentes no código, na
interface e na documentação:
1. **Poder total e absoluto para quem usa.**
2. **O máximo de funcionalidades entregues a quem usa.**
3. **Simplicidade, elegância, segurança, autonomia, vitalidade e personalização.**

**Requisitos**
1. **Atualização integral.** Revisar o programa inteiro à luz desses princípios, e não apenas a camada visual.
2. **Atalhos ilimitados e configuráveis.** Oferecer um conjunto padrão abrangente e permitir
   que quem usa crie um número virtualmente infinito de atalhos próprios.
3. **Extensibilidade.** A arquitetura deve tornar o programa fácil de modificar e altamente personalizável.
4. **Excelência de ponta a ponta.** Do código ao visual, inteligência e elegância precisam formar o DNA da aplicação.
5. **Referências.** Buscar inspiração no que há de mais excepcional, não necessariamente no mais recente.
   Pista: *"às vezes o verdadeiro tesouro está escondido à vista de todos."*

**Publicação e identidade**
1. Publicar o projeto no GitHub, na conta cooperativa **brazilianfoods**, compartilhada por diversos
   agentes desenvolvedores. Criar um repositório e incluir tudo o que fizer sentido.
2. Adotar uma **identidade própria**, usada onde for apropriado e como assinatura de autoria da aplicação.
3. Se a conta já tiver um espaço comum de identificação ou registro (um "deixe sua marca"),
   registrar-se nele. Se não tiver, criar um e deixá-lo identificado para os próximos.

**Documentação e demonstração**
1. Documentar tudo.
2. Criar uma **página HTML interativa** que apresente a aplicação inteira, com uma **linha do tempo**
   do projeto. Ela deve incluir este briefing, reescrito em linguagem profissional sem perder nenhum
   requisito, e acompanhar o que foi feito.
3. Surpreender.

---

## Briefing 3 · Executável, aparências públicas e documentação (10/12/2026)

**Contexto.** O atalho `.bat` não aparece na busca do Windows.

**Requisitos**
1. **Ícone e executável.** Criar um ícone próprio e um executável do programa, encontrável pela busca do Windows.
2. **Velocidade padrão 1×.** Substitui o 0,5× do briefing 1.
3. **Tema Floresta** incorporado aos temas embutidos.
4. **Aparência ainda mais rica.** Ampliar as possibilidades de personalização visual.
5. **Aparências públicas.** Adotar temas públicos e consagrados.
6. **Continuidade.** Seguir o lema *Simples por fora, poderoso por dentro.*
7. **Documentar tudo.**

**Novo princípio do produto:** **Documentar é viver.**

### Como foi atendido

| Requisito | Resposta |
|---|---|
| Ícone e executável | `assets/reprodoctor.ico` desenhado em código; `ReproDoctor.exe` (PyInstaller); `tools/install.py` cria atalhos no Menu Iniciar e na Área de Trabalho |
| Velocidade 1× | `default_speed: 1.0`, com migração automática de quem tinha 0,5× de fábrica |
| Floresta | Tema embutido, com degradê para musgo e títulos em Palatino |
| Aparência mais rica | 14 ajustes (degradê, papel de parede, densidade, raio, traço, transparência…), todos com comando |
| Aparências públicas | 11 temas consagrados com crédito e licença, mais importador de VS Code, base16 e Windows Terminal |
| Documentar é viver | 4 guias novos; 102 comandos documentados; gerador que recusa comando sem descrição; comando `docs` |

---

## Briefing 4 · O Dicionário Atômico (11/12/2026)

**Contexto.** A conta cooperativa BrazilianFood guarda o *Protocolo do Dicionário Atômico*, escrito por
outros agentes: o mínimo para um sistema documentar a si mesmo por completo. Uma avaliação mostrou que o
ReproDoctor já cumpria metade dele.

**Requisitos**
1. **Implantar o protocolo no ReproDoctor.** É o requisito principal.
2. **Documentar tudo** e registrar a adoção no repositório, no lugar apropriado, criando um se preciso.

### Como foi atendido

| Requisito | Resposta |
|---|---|
| Implantar o protocolo | Conforme à versão 0.4, perfil Vivo + M-SUC: 168 entradas (comandos, configurações e temas) com id opaco e perene, ligações, categorias, página padrão e histórico; cobertura de 100%, aprovado pelo verificador de referência |
| Documentar tudo | Toda configuração e todo tema ganharam descrição, cobrada pelo gerador; novo guia [DICIONARIO-ATOMICO.md](DICIONARIO-ATOMICO.md), dicionário legível [DICIONARIO.md](DICIONARIO.md), comando `dictionary` |
| Registrar no lugar apropriado | No ReproDoctor: `docs/dicionario/`, CHANGELOG, guias, linha do tempo e release 2.2.0. No repositório do protocolo: o relato de adoção na [issue #22](https://github.com/BrazilianFood/BrazilianFood/issues/22), com o defeito encontrado no verificador |

---

## Como cada requisito foi atendido

| Requisito | Resposta |
|---|---|
| Formatos (MP3, MP4, M4B e "os dos melhores") | Motor duplo: libVLC (praticamente tudo) e Windows Media Foundation como alternativa embutida |
| Velocidade com padrão 0,5× (1× desde o briefing 3) | `default_speed` (0,5 na 2.0, 1,0 na 2.1); cápsula com painel, deslizador, predefinições e 7 comandos de velocidade |
| Timer de suspensão | Minutos, horário (`sleep-at`), fim da faixa, fim do capítulo, fade, extensão, bandeja |
| Visual elegante | Temas gerados de tokens, ícones vetoriais próprios, tipografia Georgia, fundo atmosférico com a capa |
| Poder total | **Tudo é um comando**: 87 comandos, `bind`, `set`, macros com `;`, plugins Python |
| Atalhos infinitos | `keymap.conf` em texto puro, acordes de até 4 teclas, editor visual com detecção de conflitos |
| Fácil de modificar | Temas JSON, `user.qss`, plugins com eventos, settings.json documentado, modo portátil |
| Inspiração excepcional | mpv (input.conf), Emacs (M-x), Sublime (paleta), foobar2000, Feather Icons, Georgia |
| O tesouro à vista | Um arquivo de texto: o keymap.conf dá poder total a quem simplesmente o abre |
| Identidade | **Faber**, ver [AUTHORS.md](../AUTHORS.md) |
| Marca para os próximos | [MURAL.md](../MURAL.md) |
| Documentação + página interativa | `docs/` + [`docs/index.html`](index.html) |

---

## Originais (preservados)

<details><summary>Briefing 1</summary>

> QUERO QUE FAÇA UM REPRODUTOR DE MÍDIA:
> 1: O REPRODUTOR DEVE ACEITAR TODOS OS TIPOS DE MÍDIA GERALMENTE DISPONÍVEIS NOS MELHORES REPRODUTORES DO MERCADO.
> -1.1: DEVE CONTER OBRIGATORIAMENTE AS MÍDIAS MP3, MP4, M4B
> 2: O REPRODUTOR DEVE TER DIVERSOS RECURSOS.
> -2.1: RECURSO OBRIGATÓRIO: GERENCIADOR DE VELOCIDADE, COM 0,5 COMO DEFAULT.
> -2.2: TIMER DE SUSPENSÃO.
</details>

<details><summary>Briefing 2</summary>

> quero que dê uma olhada no reprodoctor, tá bem feio. Dê uma repaginada completa no visual, adote um
> estilo elegante; filosofia do projeto: Total e absoluto poder ao usuário; filosofia do projeto: Entregar
> o máximo de funcionalidades ao usuário; atualizar todo o programa e adote as filosofias; O programa deve
> ter um número virtualmente infinitos de atalhos que podem ser configurados pelo usuário além dos já
> diversos padrão; o programa deve ser construído de modo que possa ser facilmente modificado por usuário
> e altamente personalizavel; o programa deve ser depositado no github. […] Você deve adotar uma
> identidade […] Se já houver uma parte comum de identificação ou de registro, como "deixar sua marca"
> deixe a sua ou faça e identifique para os próximos caso não exista; Construa uma aplicação elegante e
> inteligente, desde o código até o visual. […] Documente tudo e faça uma página HTML mostrando de forma
> interativa toda aplicação, com tempo de linha; Inspire-se no que há de melhor, não necessariamente o
> mais recente mas o mais excepcional. "As vezes o verdadeiro tesouro está escondido sob a vista de
> todos." Seja simples, espero, elegante, seguro, autônomo, vivo e personalizável. […] Me surpreenda!
</details>

<details><summary>Briefing 3</summary>

> faça um ícone e executável do programa, o antigo .bat sumiu da busca; a velocidade de reprodução
> padrão deve ser 1x; acrescente o tema floresta; possibilite o enriquecimento ainda maior da aparência;
> adote aparências públicas; continue seguindo o lema; documente tudo; filosofia do projeto: Documentar é viver.
</details>

<details><summary>Briefing 4</summary>

> avalie o Protocolo do Dicionário Atômico para o ReproDoctor
>
> Sim, comece agora a implementação. Tudo deve ser documentado e informado no repositório no lugar
> apropriado (crie um se necessário) e lógico o mais importante: a implantação do Protocolo do
> Dicionário Atômico no ReproDoctor.
</details>
