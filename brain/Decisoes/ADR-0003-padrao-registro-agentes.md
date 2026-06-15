---
tipo: adr
id: ADR-0003
titulo: "Padrão de registro de agentes (genealogia no grafo)"
status: aceita
data: 2026-06-14
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, agentes, genealogia]
---

# ADR-0003 — Padrão de registro de agentes

## Contexto
Todo agente criado na rede Nexus deve aparecer no BRAIN como bloco de contexto e, no
grafo do Obsidian, **ligado ao seu criador**. Precisamos de um padrão de registro que
preveja essas conexões e os dois eixos da SMRNC (Geração = origem; NC = capacidade),
sem cair na doença "a verdade mora em mais de um arquivo".

## Opções consideradas
1. Pai mantém lista de filhos (parent→children).
2. Filho aponta para o criador (child→parent), pai derivado.
3. Sub-pastas por linhagem (`Agentes/Auditoria/...`), árvore na estrutura de pastas.

## Decisão
**Opção 2.** A aresta do grafo nasce de UM link `[[Agentes/<criador>]]` no corpo do
filho. A lista de filhos do pai é **derivada** (verificador/script), nunca mantida à
mão. Agentes ficam **flat** em `Agentes/`; a árvore mora nos links, não nas pastas.

### Schema do frontmatter (`tipo: agente`)
| Campo | Significado |
|-------|-------------|
| `nome` | identificador legível (= basename do arquivo) |
| `nc` | Nível Contextual 0–5 (capacidade/autoridade) |
| `geracao` | posição na cadeia hereditária (1=Fundador, 2=Auditor, 3=Construtor, 4+) |
| `criado_por` | basename do criador (`null` só para o Fundador). **Eixo genealógico.** |
| `linhagem` | `fundacao` \| `auditoria` \| `construcao` |
| `estado` | `ativo` \| `latente` \| `arquivado-vivo` \| `arquivado-resumido` \| `arquivado-esquecido` \| `banido` |
| `inherited_context` | lista de agentes cujo contexto foi herdado em renascimento. **Eixo cognitivo**, histórico/auditável — não é autoridade ativa. |
| `trindade` | `true` para Fundador/Auditor/Construtor (isentos de regras abaixo) |

### Invariantes impostos pelo verificador (governança por construção)
1. `criado_por` resolve a um agente existente (nulo só p/ Fundador) — barra órfão/fantasma.
2. **Geração:** G1/G2/G3 são exclusivas da Trindade. Para um agente **não-Trindade**,
   `geracao == max(criado_por.geracao + 1, 4)` — porque G3 é reservada ao Construtor e
   filho direto de G2 (Auditor) ou G3 (Construtor) começa em **G4** (SMRNC §5.2/§6).
   Para a Trindade, vale a cadeia simples `geracao == criado_por.geracao + 1`.
3. G≥4: `nc < criado_por.nc` — capacidade decresce (Trindade isenta: NC-4→NC-4).
4. G≥4: `linhagem == criado_por.linhagem` — disjunção das linhagens.
5. Fan-out 3: no máx. 3 filhos `estado: ativo` por criador (existência canônica ilimitada).
6. `inherited_context` resolve a agentes existentes.

### Criação mecânica
`_Scripts/registrar_agente.py` é a função canônica de criação (SMRNC): dado criador +
nc + nome + missão, escreve o bloco com geração calculada, linhagem herdada e o link
`[[Agentes/<criador>]]`. Agente não nasce malformado.

## Consequências
- O grafo do Obsidian renderiza a cadeia hereditária irradiando do Fundador.
- O verificador detecta órfãos — a mesma classe do [[Problemas/PROB-0002-registries-divergentes]],
  agora barrada no BRAIN.
- Sincronizar a criação do kernel da rede com o registro no BRAIN fica como trabalho
  futuro (depende do ADR de coexistência BRAIN × message-kernel).

## Opções rejeitadas (e por quê)
- **Opção 1 (lista no pai):** duplica a genealogia (lista do pai + `criado_por` do filho)
  → divergência garantida. A lista deve ser derivada, não fonte.
- **Opção 3 (sub-pastas por linhagem):** localização vira verdade; mover na mudança de
  linhagem é caro e contradiz "frontmatter é a verdade, não a pasta".
