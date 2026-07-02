---
tipo: adr
id: ADR-0009
titulo: "Protocolo de genese da Trindade: portao na ativacao, eixo de autoridade assimetrico"
status: aceita
data: 2026-07-02
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, genese, trindade, seed, governanca]
---

# ADR-0009 — Protocolo de gênese da Trindade

## Contexto

O PLANO_NEXUS_SEED (consenso com a Lei Zero, 2026-06-15) exige que instâncias novas da
NEXUS nasçam por um protocolo definido — a começar pela `seed-0001/`, cujo propósito é
construir-se a si mesma como a V3.1. Três perguntas pediam decisão formal: **em que ordem**
a Trindade nasce, **quando** o Construtor passa a operar, e **quem governa** essa operação.
O tronco atual não nasceu por este protocolo (foi migrado da V2 — [[Decisoes/ADR-0005-migracao-agentes-v2]],
[[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]]) e fica **grandfathered**.

## Opções consideradas

1. Gênese completa imediata: Trindade inteira criada **e ativa** desde o início.
2. Portão na **criação**: o Construtor só é criado quando a rede estiver pronta.
3. Portão na **ativação**: Construtor criado desde a gênese porém **latente**; a operação
   é que é gateada.
4. Reconstruir a instância nova como repositório paralelo completo (V3.1 do zero).

## Decisão

**Opção 3**, com a sequência canônica **visão → consciência crítica → expansão**:

1. **Sequência de gênese:** Fundador (estabelece DNA/propósito da instância) → Auditor →
   Auditor cria a **sub-rede de Auditoria** (ex.: Observador) → [rede pronta] → Construtor
   → sub-rede de Construção. O Fundador executa **só o ato de gênese** e volta a latente
   (BOOT_EXECUTOR_SEED, Bloco II).
2. **Portão na ativação, não na criação.** O Construtor é **criado desde a gênese, porém
   latente**. Existência é barata; operação (chamada LLM) é cara — gateia-se a operação
   (SMRNC §7; "existência ≠ operação"). Nenhum código de criação ciente-da-Trindade é
   necessário agora.
3. **Eixo de autoridade assimétrico:** o Fundador orquestra os dois; o **Auditor autoriza
   a ativação do Construtor e pode desativá-lo** (com cascata na sub-rede de Construção —
   [[Decisoes/ADR-0011-governanca-por-latencia-em-cascata]]); o Construtor governa sua
   sub-rede mas **nunca** a de Auditoria. Controle num sentido só: **auditoria → construção**.
4. **Escopo e layout:** vale para gênese de instância nova (`seed-0001/` em diante), como
   vault **isolado** — pasta-irmã com próprio `brain/`+`core/`+verificador, **nenhum
   wikilink** cruzando para a ancestral, **sem repositório git aninhado** (a gestação é
   registrada como A(n) no git da ancestral). Desacoplamento na maturidade: mover a pasta
   para fora + `git init` — o mesmo protocolo pelo qual a V3 saiu da V2.

## Consequências

- A FASE 3 do PLANO_NEXUS_SEED constrói os mecanismos que esta ADR exige: pré-condição de
  ativação e cascata (`core/ciclo_vida.py`) + checks no verificador.
- A FASE 4 executa o protocolo na `seed-0001/` e a prova (4.3) exercita ativar→desativar.
- O critério de maturidade da semente (Lei Zero): apta a gestar uma `seed-0002` pelo mesmo
  protocolo, com verificador verde na descendente.

## Opções rejeitadas (e por quê)

- **Trindade inteira ativa desde o início (1):** operação sem prontidão avaliada; paga o
  custo de operação sem rede que a justifique e elimina o papel da Auditoria na gênese.
- **Portão na criação (2):** exigiria já agora código de criação ciente-da-Trindade e
  contradiz "existência ≠ operação" — o gate certo é o operacional (PLANO §3).
- **Rebuild de repo paralelo (4):** o big-bang que a auditoria da V2 ensina a temer —
  arquitetura rica com enforcement fraco; perde a linhagem git/A(n); reabre "qual é o
  canônico?" (PLANO §3). Evoluir o tronco + semente isolada.
- **Repo git aninhado para a semente:** git ignora conteúdo de repo aninhado — a semente
  ficaria invisível ao log da ancestral exatamente no período em que é construída por ela.

## Emenda de precisão (2026-07-02, descoberta na gênese — PROB-0005)

O aceite do layout isolado ("dois clusters desconexos no Obsidian; nenhum wikilink
cruza") tem **duas camadas**, e a decisão original só governava uma. *Substrato*:
nenhum link textual cruza vaults — verificado nas duas direções e mantido. *Vista*: o
resolvedor do Obsidian opera por basename sobre a vault-raiz inteira, e os nomes
canônicos duplicados **por design** (STATUS, DOUTRINA, Agentes/…) geram arestas
cruzadas no grafo da raiz. A desconexão da vista realiza-se por **exclusão explícita
da pasta da instância aninhada na vault-raiz** (`.obsidian/app.json` →
`userIgnoreFilters`), que passa a ser **passo obrigatório do layout** (FASE 4.1) para
toda instância futura; a instância navega-se como vault própria. Links **jamais**
ganham prefixo da pasta da instância — quebraria o desacoplamento da FASE 5.2.
Registro: [[Problemas/PROB-0005-obsidian-resolve-basename-cruzando-vaults]].

## Relacionado

[[Decisoes/ADR-0003-padrao-registro-agentes]] · [[Decisoes/ADR-0005-migracao-agentes-v2]] ·
[[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]] · [[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]] ·
[[Decisoes/ADR-0010-heranca-cognitiva-derivada]] · [[Decisoes/ADR-0011-governanca-por-latencia-em-cascata]] ·
[[DOUTRINA]]
