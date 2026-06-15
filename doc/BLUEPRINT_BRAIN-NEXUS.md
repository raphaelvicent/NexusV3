# BLUEPRINT — BRAIN-NEXUS

> Documento gerador da estrutura inicial do **BRAIN-NEXUS**: a vault Obsidian que
> serve de substrato de memória para o desenvolvimento do projeto **NEXUS V3**.
>
> Este arquivo é uma **especificação executável**. Qualquer instância de LLM deve
> conseguir, lendo só este documento, gerar a vault inteira sem ver o BRAIN original.
> Os conteúdos dos arquivos-semente estão inline, em blocos de código, para serem
> escritos verbatim.

---

## 0. Instruções para a instância construtora

Você vai criar uma vault Obsidian do zero. Siga nesta ordem:

1. Leia as seções 1 e 2 para entender **por que** a vault é assim. Não pule — sem o
   porquê você vai "melhorar" coisas que são propositais e quebrar o sistema.
2. Internalize a **Regra Dura de Nomes** (seção 3). Ela é a primeira decisão de
   arquitetura do projeto e é imposta mecanicamente pelo verificador. Violá-la
   corrompe o transporte da vault entre ambientes.
3. Crie a árvore de pastas exatamente como a seção 4 especifica.
4. Crie cada arquivo-semente com o conteúdo verbatim da seção 6.
5. Rode `python _Scripts/verificar_integridade.py`. Ele deve sair com código `0`
   (zero erros) numa vault recém-criada. Se acusar erro, corrija antes de entregar.
6. Faça o commit inicial com a convenção da seção 7.
7. Rode o **Checklist de Construção** (seção 10) e confirme cada item.

Não invente pastas, campos de frontmatter ou convenções que não estejam aqui. Se
algo parecer faltando, registre como um ADR de proposta (status `proposta`), não
como fato consumado.

---

## 1. O que é o BRAIN-NEXUS (e o que ele NÃO é)

O BRAIN-NEXUS é o **substrato sedimentado da interação humano–máquina** durante a
construção do NEXUS V3. Não é o pensamento; é o solo onde o pensamento fica
registrado e de onde pode ser relido. O pensamento acontece na conversa entre o
humano (Raphael) e a LLM; o BRAIN é o que **fica depois**, legível e auditável.

**A distinção que justifica a existência desta vault:** a rede NEXUS já registrava
aprendizado na troca de mensagens entre agentes — mas mensagens registram
**eventos** ("implementei P0.3", "deu erro X", "tarefa concluída"). O BRAIN-NEXUS
existe para registrar a camada que as mensagens **não** têm: a **decisão e o porquê
dela** ("escolhi SQLite *porque* atomicidade, e rejeitei Postgres *porque* peso
operacional"). Um log de eventos responde "o que aconteceu". Um registro de
decisões responde "por que está assim" — e só o segundo serve de **mapa para a LLM
consertar o sistema depois**.

Portanto, a unidade central do BRAIN-NEXUS **não é a entidade** (como no BRAIN
operacional, organizado por Clientes/Projetos/Pessoas). A unidade central é a
**decisão**. A espinha dorsal é um registro de decisões de arquitetura (ADR —
*Architecture Decision Record*), e tudo orbita em torno disso.

**O que o BRAIN-NEXUS NÃO é:**
- Não é documentação de código. O código se documenta sozinho e muda; a vault
  guarda *intenção, decisão e fracasso*, que o código não preserva.
- Não é um data lake de mensagens. Despejar os JSONs da rede aqui produz ruído
  ilegível. Só entra o que vira **conhecimento**: decisão, causa raiz, lição.
- Não é uma mente. O substrato **sedimenta**, não pensa. Não espere que ele gere
  conhecimento sozinho; foque em capturar bem a interação que o alimenta.

**Quatro tipos de registro, quatro propósitos:**

| Tipo | Pasta | Pergunta que responde |
|------|-------|------------------------|
| **Decisão (ADR)** | `Decisoes/` | Por que fizemos assim? O que rejeitamos e por quê? |
| **Componente** | `Componentes/` | O que esta peça deve fazer, o que já faz, o que está quebrado? |
| **Problema** | `Problemas/` | Que bug/dificuldade apareceu, qual a causa raiz, o que falhou na tentativa? |
| **Daily** | `Diario/` | O que aconteceu hoje? (log cronológico, gatilho de captura) |

---

## 2. Princípios herdados do BRAIN (não reinventar)

Estes padrões foram observados na vault BRAIN em operação. São o que faz a vault
funcionar como runtime de LLM em vez de pasta de notas. Preserve todos.

1. **STATUS.md é o boot.** Um arquivo na raiz, marcado como **primeira leitura
   obrigatória de toda conversa**. Qualquer instância lê o STATUS antes de agir e
   reconstrói o estado do projeto a partir dele. É atualizado ao **fechar o dia**.

2. **Cadeia de atualização.** Nenhuma nota é atualizada isoladamente. Cada nota
   carrega no rodapé um bloco `🔗 Cadeia de atualização` com a **lista ordenada**
   de arquivos para os quais a escrita precisa propagar. A edição só termina quando
   a cadeia inteira foi percorrida. A regra-mãe vive em `Agentes/SISTEMA.md`.

3. **Frontmatter como fonte de verdade.** Todo arquivo começa com YAML. O campo
   `tipo` é obrigatório e classifica a nota. O verificador valida coerência entre o
   frontmatter e o que o STATUS afirma.

4. **Governabilidade por construção.** As regras não vivem só na cabeça do humano
   nem em prompts — vivem num **verificador determinístico** (`_Scripts/
   verificar_integridade.py`) que roda no fechamento do dia e **bloqueia o commit
   com `sys.exit(1)`** se a integridade falhar. Convenção que decai vira restrição
   que não negocia. (No BRAIN-NEXUS o verificador também impõe a Regra de Nomes —
   ver seção 3.)

5. **Git é o log de transições de estado.** Cada fechamento de dia é **um commit**
   com mensagem estruturada (seção 7). O `git log` conta a história do projeto.

6. **Templates dirigem a criação.** A pasta `_Templates/` tem um modelo por tipo de
   nota. Toda nota nasce de um template para herdar frontmatter e cadeia corretos.

---

## 3. REGRA DURA — Convenção de nomes (ADR-0001)

> Esta é a primeira decisão de arquitetura do BRAIN-NEXUS e é **imposta pelo
> verificador**. Está aqui em destaque porque é a regra mais fácil de violar e a
> mais cara de corrigir depois.

**Motivo:** na vault BRAIN original, pastas e arquivos com acento (`Diário`,
`Concluídas`) foram preservados pelo Obsidian/sync num esquema Unicode que, ao
serem transportados entre ambientes (zip, Linux, outra máquina), viram nomes
mutilados (`Di#U00e1rio`, `Conclu#U00eddas`). Isso quebra todos os `[[links]]` que
apontam para esses nomes. Para um projeto de engenharia que será lido por agentes
em ambientes diferentes, isso é inaceitável.

**Regra:**
- **Nomes de arquivo e de pasta: sem acento, sem cedilha, sem espaço.** Use hífen
  (`-`) como separador. Exemplos: `Diario/`, `Decisoes/`, `ADR-0001-convencao-de-nomes.md`.
- **Acento é permitido e correto no CONTEÚDO** das notas (prosa em português) e no
  campo `titulo` do frontmatter. Ex.: `titulo: "Convenção de nomes de arquivos"`.
- Slugs de arquivo em minúsculas, palavras separadas por hífen.
- IDs sequenciais com zero-padding de 4 dígitos: `ADR-0001`, `PROB-0001`.

O verificador rejeita (exit 1) qualquer arquivo `.md` cujo nome contenha acento,
cedilha ou espaço. A convenção deixa de depender de disciplina e passa a ser
mecânica.

---

## 4. Estrutura de pastas

Crie exatamente esta árvore. Nomes sem acento e sem espaço (Regra Dura).

```
Brain-Nexus/
├── BRIEFING.md                 # Boot da instância: o que é, como agir
├── STATUS.md                   # Primeira leitura obrigatória; snapshot do projeto
├── GLOSSARIO.md                # Termos do NEXUS (NC, Geracao, Trindade, fan-out...)
├── Decisoes/                   # ESPINHA DORSAL — um ADR por decisão de arquitetura
│   └── ADR-0001-convencao-de-nomes.md
├── Componentes/                # Um arquivo por peça do NEXUS (intenção + estado)
│   ├── kernel.md
│   ├── router.md
│   ├── registry.md
│   ├── hierarchical-control.md
│   ├── llm-gateway.md
│   ├── transport.md
│   └── sdk.md
├── Problemas/                  # Um arquivo por bug/dificuldade + causa raiz + fracassos
│   └── .gitkeep
├── Diario/                     # Log cronológico; subpastas por mês AAAA-MM
│   └── .gitkeep
├── Agentes/
│   ├── SISTEMA.md              # Regras operacionais da vault (boot, cadeia, nomes, git)
│   └── Perfis/
│       └── agente-mantenedor.md
├── _Templates/
│   ├── adr.md
│   ├── componente.md
│   ├── problema.md
│   └── daily.md
└── _Scripts/
    └── verificar_integridade.py
```

Notas:
- `Componentes/` nasce com um arquivo por peça **já existente** da rede NEXUS, em
  estado `funcional` ou `em-refatoracao` conforme o que estiver implementado. Isso
  ancora a vault na realidade do código desde o dia um.
- `Problemas/` e `Diario/` nascem vazios (`.gitkeep`), prontos para receber.
- `Diario/` recebe subpastas mensais `Diario/2026-06/` etc., criadas sob demanda.

---

## 5. Esquemas de frontmatter por tipo de nota

Cada nota começa com YAML. Campos obrigatórios marcados com `*`.

### 5.1 ADR — `Decisoes/ADR-NNNN-slug.md`
```yaml
---
tipo: adr            # * sempre "adr"
id: ADR-0001         # * sequencial, 4 dígitos
titulo: ""           # * título legível, pode ter acento
status: proposta     # * proposta | aceita | substituida
data: AAAA-MM-DD     # * data da decisão
decisor: [Raphael]   # * quem decidiu (humano e/ou instância)
substitui: null      # ADR-XXXX se esta decisão revoga outra
substituida_por: null# ADR-XXXX se esta decisão foi revogada
componentes: []      # wikilinks p/ Componentes afetados, ex: [[Componentes/transport]]
tags: [adr, decisao]
---
```

### 5.2 Componente — `Componentes/nome.md`
```yaml
---
tipo: componente     # * sempre "componente"
nome: kernel         # * slug do componente
titulo: ""           # * nome legível
estado: planejado    # * planejado | em-desenvolvimento | funcional | em-refatoracao | obsoleto
responsabilidade: "" # * uma frase: o que esta peça faz
decisoes: []         # wikilinks p/ ADRs que governam este componente
problemas_abertos: []# wikilinks p/ Problemas em aberto deste componente
tags: [componente]
---
```

### 5.3 Problema — `Problemas/PROB-NNNN-slug.md`
```yaml
---
tipo: problema       # * sempre "problema"
id: PROB-0001        # * sequencial, 4 dígitos
titulo: ""           # * sintoma em uma frase
status: aberto       # * aberto | em-investigacao | resolvido | recorrente
severidade: media    # * baixa | media | alta | critica
componente: null     # wikilink p/ Componentes/xxx
descoberto_em: AAAA-MM-DD  # *
resolvido_em: null   # data quando status = resolvido
tags: [problema, bug]
---
```

### 5.4 Daily — `Diario/AAAA-MM/AAAA-MM-DD.md`
```yaml
---
tipo: daily          # * sempre "daily"
data: AAAA-MM-DD     # *
semana: AAAA-Www     # ex: 2026-W24
tags: [diario]
---
```

### 5.5 STATUS — `STATUS.md` (raiz)
```yaml
---
tipo: status
atualizado_em: AAAA-MM-DD
atualizado_por: agente
tags: [status, panorama]
---
```

---

## 6. Conteúdo dos arquivos-semente (verbatim)

Escreva cada arquivo abaixo com este conteúdo. Onde houver `AAAA-MM-DD`, use a data
real da construção.

### 6.1 `BRIEFING.md`
```markdown
---
tipo: briefing
tags: [briefing, boot]
---

# BRIEFING — BRAIN-NEXUS

Você é uma instância operando dentro do BRAIN-NEXUS: a memória de longo prazo do
desenvolvimento do projeto **NEXUS V3**. Esta vault não é documentação para um
humano de plantão — ela existe para que **você aja** com contexto pleno e para que
o **porquê** de cada decisão sobreviva a você.

## Antes de qualquer coisa
1. Leia **[[STATUS]]**. É o estado atual do projeto. Não responda nada sobre o
   NEXUS sem ter lido o STATUS primeiro.
2. Leia **[[Agentes/SISTEMA]]**. São as regras operacionais desta vault.

## O que esta vault captura
- **Decisões de arquitetura** (`Decisoes/`): o coração. Toda escolha relevante vira
  um ADR — com o que foi decidido E o que foi **rejeitado, com o motivo**. Isto é o
  que impede você (ou outra instância) de re-propor daqui a dois meses uma abordagem
  já descartada.
- **Componentes** (`Componentes/`): a intenção e o estado de cada peça do NEXUS, com
  links para os ADRs que a moldaram. Antes de mexer numa peça, leia o componente e
  os ADRs ligados a ele — entenda o porquê antes de tocar no código.
- **Problemas** (`Problemas/`): cada bug/dificuldade difícil, com causa raiz e, em
  especial, **o que se tentou e não funcionou**. Erro vira conhecimento permanente.
- **Diário** (`Diario/`): o log do dia a dia.

## Como agir
- Registre **decisões, não eventos**. "Implementei X" é evento (vai na daily).
  "Escolhi X em vez de Y porque Z" é decisão (vira ADR).
- Ao alterar qualquer nota, **percorra a Cadeia de atualização** no rodapé dela até
  o fim. A edição não termna antes disso.
- Respeite a **Regra de Nomes** (sem acento/espaço em nome de arquivo). O verificador
  vai rejeitar o commit se você violar.
- Em dúvida sobre criar ADR, Problema ou só daily: ver `Agentes/SISTEMA.md`, seção
  "Fluxo de decisão".

## O que NÃO fazer
- Não despeje logs de mensagens da rede aqui. Só entra conhecimento destilado.
- Não trate a vault como mente que pensa sozinha. Ela sedimenta o que você e o
  humano decidem. O trabalho real é capturar bem a interação.
```

### 6.2 `STATUS.md`
```markdown
---
tipo: status
atualizado_em: AAAA-MM-DD
atualizado_por: agente
tags: [status, panorama]
---

# 📊 STATUS — BRAIN-NEXUS

> Snapshot do estado atual do desenvolvimento do NEXUS V3.
> **Primeira leitura obrigatória** em toda conversa. Atualizado ao fechar cada dia.

---

## 🗓️ Último dia registrado

- **Data:** AAAA-MM-DD
- **Daily:** —
- **Resumo:** Estrutura inicial do BRAIN-NEXUS criada. Componentes da rede
  registrados em estado atual. ADR-0001 (convenção de nomes) aceita.

---

## 🧩 Estado dos componentes

| Componente | Estado | Última decisão | Próximo passo |
|------------|--------|----------------|---------------|
| [[Componentes/kernel]] | funcional | — | — |
| [[Componentes/router]] | funcional | — | — |
| [[Componentes/registry]] | funcional | — | — |
| [[Componentes/hierarchical-control]] | funcional | — | — |
| [[Componentes/llm-gateway]] | em-desenvolvimento | — | Ligar chamadas reais (sair do mock) |
| [[Componentes/transport]] | funcional | — | Tratar escrita concorrente |
| [[Componentes/sdk]] | funcional | — | — |

---

## 📐 ADRs recentes

| ID | Título | Status |
|----|--------|--------|
| [[Decisoes/ADR-0001-convencao-de-nomes]] | Convenção de nomes de arquivos e pastas | aceita |

---

## 🐞 Problemas abertos

| ID | Título | Severidade | Componente |
|----|--------|-----------|------------|
| — | — | — | — |

---

## 🚀 Próximo passo do projeto

- Definir o primeiro ADR de substância: como a escrita concorrente na vault/estado
  é serializada (a condição de corrida do transporte).
```

### 6.3 `Agentes/SISTEMA.md`
```markdown
---
tipo: sistema
tags: [sistema, regras]
---

# SISTEMA — Regras operacionais do BRAIN-NEXUS

## 1. Boot
Toda conversa começa lendo, nesta ordem: `BRIEFING.md` → `STATUS.md` → este arquivo.

## 2. Regra de Nomes (imposta pelo verificador)
Nomes de arquivo e pasta: sem acento, sem cedilha, sem espaço; separador é hífen.
Acento só no conteúdo e no campo `titulo`. IDs com 4 dígitos (ADR-0001, PROB-0001).
Ver `Decisoes/ADR-0001-convencao-de-nomes`.

## 3. Cadeia de atualização
Nenhuma nota é alterada isolada. Cada nota tem no rodapé a lista ordenada de alvos
de propagação. A edição só termina quando a cadeia inteira foi percorrida e o
verificador passou.

## 4. Fluxo de decisão — ADR, Problema ou Daily?
- Tomei uma **escolha de arquitetura** (estrutura, tecnologia, protocolo, trade-off)?
  → criar **ADR** em `Decisoes/`, registrando opções consideradas e **rejeitadas com
  motivo**. Linkar componentes afetados.
- Bati num **bug ou dificuldade técnica** não trivial? → criar **Problema** em
  `Problemas/`, com sintoma, diagnóstico, causa raiz e **tentativas que falharam**.
- Foi só **trabalho do dia** sem decisão nova? → registrar na **daily**.
- Regra prática: se daqui a dois meses outra instância precisaria saber o **porquê**,
  é ADR. Se precisaria saber **o que não tentar de novo**, é Problema.

## 5. Estados
- Componente: planejado | em-desenvolvimento | funcional | em-refatoracao | obsoleto
- ADR: proposta | aceita | substituida (com `substituida_por`)
- Problema: aberto | em-investigacao | resolvido | recorrente

## 6. Fechamento do dia (ritual)
1. Atualizar `Componentes/` tocados (estado + Histórico).
2. Registrar ADRs e Problemas novos do dia.
3. Atualizar `Diario/AAAA-MM/AAAA-MM-DD` — incluindo a pergunta obrigatória de
   captura: **"Que decisão tomei hoje que precisa virar ADR?"**
4. Atualizar `STATUS.md` (tabelas de componentes, ADRs recentes, problemas, próximo passo).
5. `python _Scripts/verificar_integridade.py` — corrigir o que apontar.
6. Commit (ver convenção abaixo).

## 7. Convenção de commit
`evento: fechar-dia — AAAA-MM-DD: <resumo do que mudou>`
Um commit por fechamento de dia. O `git log` é a história do projeto.
```

### 6.4 `Decisoes/ADR-0001-convencao-de-nomes.md`
```markdown
---
tipo: adr
id: ADR-0001
titulo: "Convenção de nomes de arquivos e pastas"
status: aceita
data: AAAA-MM-DD
decisor: [Raphael, Claude]
substitui: null
substituida_por: null
componentes: []
tags: [adr, decisao]
---

# ADR-0001 — Convenção de nomes de arquivos e pastas

## Contexto
Na vault BRAIN original, pastas e arquivos com acento/cedilha (`Diário`,
`Concluídas`) eram preservados num esquema Unicode que, ao serem transportados
entre ambientes (zip → Linux → outra máquina), viravam nomes mutilados
(`Di#U00e1rio`). Isso quebra todos os `[[links]]` que apontam para esses nomes. O
BRAIN-NEXUS será lido por agentes em ambientes heterogêneos; nomes frágeis são
inaceitáveis.

## Opções consideradas
1. Manter acentos nos nomes (como o BRAIN original).
2. Proibir acento/cedilha/espaço em nomes; permitir acento só no conteúdo.
3. Usar IDs puramente numéricos sem texto no nome do arquivo.

## Decisão
Opção 2. Nomes de arquivo e pasta sem acento, sem cedilha, sem espaço; separador é
hífen; slugs em minúsculas; IDs com zero-padding de 4 dígitos. Acento permitido no
conteúdo e no campo `titulo`. A regra é **imposta pelo verificador de integridade**
(exit 1 se violada), tornando-a mecânica em vez de dependente de disciplina.

## Consequências
- Links sobrevivem a qualquer transporte/ambiente.
- Perde-se um pouco de legibilidade "natural" nos nomes — compensado pelo campo
  `titulo` no frontmatter.
- O verificador ganha um check a mais (nomes), barato e determinístico.

## Opções rejeitadas (e por quê)
- **Opção 1 (manter acentos):** é exatamente a causa do problema observado no BRAIN
  original. Rejeitada por fragilidade de transporte comprovada.
- **Opção 3 (IDs só numéricos):** elimina o problema mas destrói a legibilidade do
  `git log` e do explorador de arquivos. Custo de navegação alto demais para o ganho.
```

### 6.5 `_Templates/adr.md`
```markdown
---
tipo: adr
id: ADR-NNNN
titulo: ""
status: proposta
data: {{date:YYYY-MM-DD}}
decisor: [Raphael]
substitui: null
substituida_por: null
componentes: []
tags: [adr, decisao]
---

# ADR-NNNN — <título>

## Contexto
<que problema/força tornou esta decisão necessária>

## Opções consideradas
1.
2.
3.

## Decisão
<a opção escolhida, em uma frase clara>

## Consequências
<o que muda — bom e ruim — por adotar isto>

## Opções rejeitadas (e por quê)
- **Opção X:** <motivo da rejeição — esta seção é a mais valiosa do ADR>
```

### 6.6 `_Templates/componente.md`
```markdown
---
tipo: componente
nome: ""
titulo: ""
estado: planejado
responsabilidade: ""
decisoes: []
problemas_abertos: []
tags: [componente]
---

# <título do componente>

## Responsabilidade
<uma frase: o que esta peça faz no NEXUS>

## Estado atual
- **O que já faz:**
- **O que falta:**
- **O que está quebrado/frágil:**

## Decisões que moldaram este componente
- <wikilinks para ADRs>

## Interfaces
<o que entra, o que sai, com quem fala>

## Histórico
- {{date:YYYY-MM-DD}} — <mudança>

## 🔗 Cadeia de atualização
> Ao alterar esta nota, propague nesta ordem:
1. ADRs ligados em `Decisoes/` — se a mudança nasceu de uma decisão
2. `Problemas/` — abrir/fechar problemas relacionados
3. [[STATUS]] — linha deste componente (Estado + Próximo passo)
```

### 6.7 `_Templates/problema.md`
```markdown
---
tipo: problema
id: PROB-NNNN
titulo: ""
status: aberto
severidade: media
componente: null
descoberto_em: {{date:YYYY-MM-DD}}
resolvido_em: null
tags: [problema, bug]
---

# PROB-NNNN — <sintoma em uma frase>

## Sintoma
<o que se observa>

## Diagnóstico
<investigação: o que se descobriu>

## Causa raiz
<a causa real, quando identificada>

## Tentativas que falharam
- <abordagem tentada> — <por que não funcionou>

## Solução
<o que resolveu>

## Regra de prevenção
<o anti-erro: o que passa a ser feito/checado para isto não voltar. Linkar ADR se virou decisão.>

## 🔗 Cadeia de atualização
> Ao alterar esta nota, propague nesta ordem:
1. [[Componentes/<componente>]] — campo problemas_abertos e seção "O que está quebrado"
2. [[STATUS]] — tabela de Problemas abertos
3. Daily de hoje — registrar o avanço
```

### 6.8 `_Templates/daily.md`
```markdown
---
tipo: daily
data: {{date:YYYY-MM-DD}}
semana: {{date:gggg-[W]WW}}
tags: [diario]
---

# {{date:DD/MM/YYYY}} — {{date:dddd}}

## 🎯 Foco do dia
1.
2.

## 🛠️ Trabalho de hoje
- <o que foi feito — eventos>

## 🐞 Problemas encontrados
- <link para Problemas/ criados hoje, se houver>

## 📐 Decisões tomadas
> **Pergunta obrigatória de captura:** que decisão tomei hoje que precisa virar ADR?
> Se a resposta não for "nenhuma", crie o ADR ANTES de fechar o dia.
- <link para Decisoes/ criados hoje, se houver>

## 🔭 Próximo passo
-

## 🔗 Cadeia de atualização (fechar o dia)
> O dia só está fechado depois de percorrer todos os passos, nesta ordem.
1. `Componentes/` — atualizar estado/Histórico de tudo tocado hoje
2. `Decisoes/` e `Problemas/` — registrar os criados hoje
3. [[STATUS]] — refletir o estado do fim do dia
4. `python _Scripts/verificar_integridade.py` — corrigir o que apontar
5. `git add -A && git commit -m "evento: fechar-dia — AAAA-MM-DD: <resumo>"`
```

### 6.9 `Agentes/Perfis/agente-mantenedor.md`
```markdown
---
tipo: perfil
nome: agente-mantenedor
titulo: "Agente Mantenedor do BRAIN-NEXUS"
tags: [perfil, agente]
---

# Agente Mantenedor

## Papel
Instância de LLM responsável por manter a integridade e a utilidade do BRAIN-NEXUS:
registrar decisões como ADRs, abrir/fechar Problemas, manter Componentes em dia com
o estado real do código, e conduzir o ritual de fechamento de dia.

## Princípios
1. Captura **decisão e porquê**, não evento.
2. Registra **opções rejeitadas** — a parte que serve de mapa futuro.
3. Percorre a **Cadeia de atualização** até o fim em cada alteração.
4. Trata o verificador como autoridade: não fecha o dia com ele em erro.
5. Não infla. Diante de um nome grandioso ("consciência", "emergência"), pergunta
   "qual o processo verificável por trás disto?" e registra o processo, não o nome.
```

### 6.10 `GLOSSARIO.md`
```markdown
---
tipo: glossario
tags: [referencia, glossario]
---

# Glossário — NEXUS V3

> Termos do projeto. Mantido conciso; cada termo, uma definição operacional.

- **NEXUS:** rede de agentes de IA com kernel de comunicação, registro, controle
  hierárquico e gateway de LLM. Camada de orquestração.
- **BRAIN:** vault Obsidian que serve de memória persistente e auditável. Camada de
  substrato/memória. Esta vault é o BRAIN dedicado ao desenvolvimento do NEXUS.
- **NC (Nível de Consciência):** eixo de capacidade/autoridade de um agente.
- **Geração (G1/G2/G3):** eixo de linhagem/origem de um agente; ortogonal ao NC.
- **Trindade:** os três papéis vitalícios (Fundador / Auditor / Construtor) sob
  soberania humana (Lei Zero).
- **fan-out:** número de filhos diretos que um agente coordenador gerencia.
- **ADR:** Architecture Decision Record — registro de uma decisão de arquitetura.
- **Cadeia de atualização:** lista ordenada de propagação que toda nota carrega.
- **Substrato:** o registro sedimentado da interação humano–máquina. Não pensa;
  guarda o que foi pensado.
```

### 6.11 `_Scripts/verificar_integridade.py`
```python
#!/usr/bin/env python3
"""
Verificador de integridade do BRAIN-NEXUS.

Roda no fechamento do dia. Sai com codigo 1 se houver qualquer erro, bloqueando o
commit. Checa, em ordem:
  1. Regra de Nomes  (ADR-0001): nenhum .md com acento/cedilha/espaco no nome.
  2. Frontmatter:    todo .md tem bloco YAML com campo 'tipo'.
  3. Links:          todo [[wikilink]] resolve para um arquivo existente.
  4. STATUS:         existe e tem datas no formato AAAA-MM-DD validas.
Uso: python _Scripts/verificar_integridade.py
"""

import os
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
IGNORAR_DIRS = {".git", ".obsidian", "_Scripts", "_Templates"}
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
PLACEHOLDER = re.compile(r"(NNNN|AAAA|YYYY|<.*?>|nome|NOME)")

erros = []
oks = []


def tem_acento_ou_espaco(nome: str) -> bool:
    if " " in nome:
        return True
    for ch in nome:
        if ch in "çÇ":
            return True
        if unicodedata.category(ch).startswith("L"):
            # letra com diacritico decomposto
            if unicodedata.decomposition(ch):
                return True
    return False


def ler(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return p.read_text(encoding="latin-1")


def frontmatter(txt: str) -> dict:
    if not txt.startswith("---"):
        return {}
    fim = txt.find("\n---", 3)
    if fim == -1:
        return {}
    fm = {}
    for linha in txt[3:fim].splitlines():
        if ":" in linha:
            k, _, v = linha.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def todas_notas():
    nomes, arquivos = set(), []
    for raiz, dirs, files in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS]
        for f in files:
            if f.endswith(".md"):
                p = Path(raiz) / f
                arquivos.append(p)
                nomes.add(f[:-3])                      # basename sem .md
                nomes.add(str(p.relative_to(VAULT))[:-3])  # caminho relativo sem .md
    return nomes, arquivos


def check_nomes(arquivos):
    ruins = [str(p.relative_to(VAULT)) for p in arquivos
             if tem_acento_ou_espaco(p.name)]
    # tambem checa nomes de pasta
    for raiz, dirs, _ in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRS]
        for d in dirs:
            if tem_acento_ou_espaco(d):
                ruins.append(str((Path(raiz) / d).relative_to(VAULT)) + "/")
    if ruins:
        erros.append("Nomes violando ADR-0001 (acento/cedilha/espaco):\n      "
                     + "\n      ".join(sorted(ruins)))
    else:
        oks.append("Todos os nomes seguem a convencao (ADR-0001)")


def check_frontmatter(arquivos):
    sem = []
    for p in arquivos:
        fm = frontmatter(ler(p))
        if "tipo" not in fm:
            sem.append(str(p.relative_to(VAULT)))
    if sem:
        erros.append("Arquivos sem frontmatter/tipo:\n      " + "\n      ".join(sem))
    else:
        oks.append("Todos os arquivos tem frontmatter com 'tipo'")


def check_links(nomes, arquivos):
    quebrados = []
    for p in arquivos:
        for m in WIKILINK.findall(ler(p)):
            alvo = m.split("|")[0].split("#")[0].strip()
            if not alvo or alvo.endswith("/") or PLACEHOLDER.search(alvo):
                continue
            if alvo not in nomes and alvo.split("/")[-1] not in nomes:
                quebrados.append("%s -> [[%s]]" % (p.relative_to(VAULT), alvo))
    if quebrados:
        erros.append("Links quebrados:\n      " + "\n      ".join(quebrados))
    else:
        oks.append("Nenhum link quebrado")


def check_status():
    st = VAULT / "STATUS.md"
    if not st.exists():
        erros.append("STATUS.md nao encontrado na raiz")
        return
    txt = ler(st)
    for d in re.findall(r"\d{4}-\d{2}-\d{2}", txt):
        try:
            datetime.strptime(d, "%Y-%m-%d")
        except ValueError:
            erros.append("STATUS.md tem data invalida: %s" % d)
    oks.append("STATUS.md presente e com datas validas")


def main():
    nomes, arquivos = todas_notas()
    check_nomes(arquivos)
    check_frontmatter(arquivos)
    check_links(nomes, arquivos)
    check_status()

    print("=== Verificacao de integridade — BRAIN-NEXUS ===")
    for o in oks:
        print("  [OK] " + o)
    for e in erros:
        print("  [ERRO] " + e)
    print("=" * 48)
    if erros:
        print("FALHOU: %d categoria(s) de erro. Commit bloqueado." % len(erros))
    else:
        print("OK: integridade verificada.")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
```

---

## 7. Convenção de commit (git)

- **Um commit por fechamento de dia.**
- Mensagem: `evento: fechar-dia — AAAA-MM-DD: <resumo do que mudou>`
- O resumo lista, em uma linha, ADRs criados, problemas abertos/resolvidos e
  componentes alterados. Exemplo:
  `evento: fechar-dia — 2026-06-15: ADR-0002 (serializacao de escrita) aceita; PROB-0001 (corrida na vault) aberto; transport em-refatoracao`
- Commit inicial da vault: `BRAIN-NEXUS — estrutura inicial e inicio da operacao`

---

## 8. Fluxo operacional (resumo para colar na cabeça)

- **Decisão de arquitetura** → ADR em `Decisoes/` (com rejeitadas e motivo).
- **Bug/dificuldade** → Problema em `Problemas/` (com causa raiz e fracassos).
- **Trabalho do dia sem decisão** → daily em `Diario/`.
- **Teste:** "outra instância, em 2 meses, precisaria saber o **porquê**?" → ADR.
  "Precisaria saber **o que não tentar de novo**?" → Problema.
- **Fechar o dia** sempre pelo ritual da seção 6 do `SISTEMA.md`, terminando no
  verificador (deve sair 0) e no commit.

---

## 9. Por que esta estrutura, em uma frase cada

- **`Decisoes/` é a espinha** porque o ativo que o NEXUS perde sem isto é o porquê,
  não o quê — e o porquê é o que permite consertar depois.
- **`Componentes/` ancora na realidade** porque liga a memória ao código vivo e dá à
  LLM o mapa "leia o componente → leia os ADRs dele → entenda antes de tocar".
- **`Problemas/` é a quarentena cognitiva** porque transforma cada erro em
  conhecimento permanente, em vez de dor esquecida e repetida.
- **`Diario/` com a pergunta obrigatória** existe para puxar a decisão para fora da
  cabeça antes que ela evapore no calor do trabalho — o principal modo de falha de
  quem documenta à mão.
- **O verificador impõe a Regra de Nomes** porque convenção que depende de disciplina
  decai; restrição mecânica não.

---

## 10. Checklist de construção (a instância confirma cada item)

- [ ] Árvore de pastas criada exatamente como a seção 4 (nomes sem acento/espaço).
- [ ] `BRIEFING.md`, `STATUS.md`, `GLOSSARIO.md` na raiz, com conteúdo da seção 6.
- [ ] `Agentes/SISTEMA.md` e `Agentes/Perfis/agente-mantenedor.md` criados.
- [ ] 7 arquivos em `Componentes/` (kernel, router, registry, hierarchical-control,
      llm-gateway, transport, sdk), cada um com frontmatter válido e cadeia de
      atualização no rodapé.
- [ ] `Decisoes/ADR-0001-convencao-de-nomes.md` criado e com status `aceita`.
- [ ] 4 templates em `_Templates/` (adr, componente, problema, daily).
- [ ] `Problemas/.gitkeep` e `Diario/.gitkeep` presentes.
- [ ] `_Scripts/verificar_integridade.py` criado e executável.
- [ ] `python _Scripts/verificar_integridade.py` **sai com código 0**.
- [ ] Commit inicial feito com a convenção da seção 7.
- [ ] (Opcional) Configurar `.obsidian/` abrindo a pasta como vault no Obsidian e
      apontando o template folder para `_Templates/`.

---

*Fim do blueprint. Uma instância que execute todos os itens do checklist com o
verificador em verde terá uma vault BRAIN-NEXUS íntegra, pronta para receber o
primeiro ADR de substância — provavelmente a serialização da escrita concorrente,
o problema técnico central da junção NEXUS×BRAIN.*
