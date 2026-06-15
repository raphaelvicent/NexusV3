---
tipo: adr
id: ADR-0004
titulo: "Arquitetura do core V3: BRAIN-nativo, primitivo blackboard"
status: aceita
data: 2026-06-14
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, core, arquitetura]
---

# ADR-0004 — Arquitetura do core V3

## Contexto
Os agentes ainda rodam sobre o core da V2 (CommunicationKernel + SQLite + registry +
transport + validator). O core V2 é **message-passing** (agentes trocam UMF por um
kernel). A tese da V3 é **contexto-first**: agente *é* bloco de contexto no BRAIN e a
coordenação se dá pelo meio compartilhado (blackboard/estigmergia — VISÃO MKR §10.5).
Message-passing é o primitivo errado para a ontologia da V3. Além disso, o BRAIN já
existe **antes** do core (ao contrário da V2, onde o kernel veio primeiro e a memória
foi parafusada), o que abre a chance de um core nascido sobre o substrato.

## Opções consideradas
1. **Estender o core V2** (adaptar o message-kernel para apontar ao BRAIN).
2. **Core V3 BRAIN-nativo, primitivo blackboard** (sem barramento de mensagens).
3. **Híbrido**: blackboard como base + camada fina de eventos/triggers desde já.

## Decisão (proposta)
**Opção 2.** O core V3 é uma camada **fina e BRAIN-nativa**, não um daemon de
mensagens. Mapeamento:

| Função | V2 | Core V3 |
|--------|----|---------|
| Substrato C(n) | SQLite `data.db` | a vault BRAIN |
| Registry | `registry.json` + `.nexus` (divergentes) | `Agentes/` — fonte única |
| Log de A(n) | audit log JSONL | git + `Diario/` |
| Integridade | (ausente no runtime) | `verificar_integridade.py` (exit 1) |
| Criação | manual | `registrar_agente.py` |
| Coordenação | UMF message bus | blackboard + cadeia de atualização |

Código novo a escrever (mínimo): pacote `NexusV3/core/` expondo as operações SMRNC
sobre a vault — `ler_estado` (C(n)), transições de ciclo de vida com cap/fan-out,
ritual de A(n) (registro no diário + commit). Mediação F↔C por convenção de posse de
seção/arquivo, não por bus.

### Escopo gated (Horizonte 2 — NÃO construir agora)
Serialização de escrita concorrente, locks, execução autônoma sem chat, verificação
por-escrita, barramento de eventos. Só quando existirem agentes concorrentes de fato.
Construir antes = complexidade sem uso (proibido).

### Migração
O core V2 permanece como rede viva e referência (222 testes passam) até o core V3
provar-se. O core V3 nasce limpo em `NexusV3/core/`, sem ruído operacional (sem o lixo
de teste do registry — [[Problemas/PROB-0002-registries-divergentes]]). Quando provado,
supera a V2. Isto **substitui** a antiga questão de "coexistência BRAIN × message-kernel":
não é ponte, é caminho de substituição.

## Consequências
- O core V3 expressa a tese (agente é contexto) no próprio primitivo.
- PROB-0002 morre por construção (registry = `Agentes/`, fonte única).
- Os ganhos da V2 (split messages/deliveries, audit log) viram **referência de design**,
  não código a carregar.
- Risco gerenciado: nada de big-bang rewrite; prova-se pequeno, V2 segue rodando.

## Opções rejeitadas (e por quê)
- **Opção 1 (estender V2):** carrega o primitivo message-passing que contradiz a tese,
  e herda o ruído operacional (registries, transport legado).
- **Opção 3 (híbrido já):** adiciona camada de eventos sem uso concorrente que a
  justifique — viola "provar pequeno antes de escalar grande".

## Relacionado
[[Decisoes/ADR-0002-unidade-de-organizacao]] · [[Decisoes/ADR-0003-padrao-registro-agentes]] ·
[[Problemas/PROB-0002-registries-divergentes]]
