---
tipo: adr
id: ADR-0011
titulo: "Governanca por latencia em cascata + auditoria vertical (o eixo auditoria->construcao)"
status: aceita
data: 2026-07-02
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, governanca, cascata, ciclo-de-vida, seed]
---

# ADR-0011 — Governança por latência em cascata + auditoria vertical

## Contexto

O portão na ativação ([[Decisoes/ADR-0009-protocolo-de-genese-da-trindade]]) precisa de
mecanismo: o que acontece com a sub-rede quando o Auditor desativa o Construtor? Como a
prontidão para ativar é avaliada? E como impedir que o estado ruim (operação sem
governança) exista sem ser visto? O estado de agente vive no frontmatter (SISTEMA §4;
[[Decisoes/ADR-0003-padrao-registro-agentes]]) e a lição da V2 é uma só: garantia por
convenção apodrece — **enforce por construção**.

## Opções consideradas

1. Sem portão: ativação livre; governança por convenção documental.
2. Cascata pela estrutura de pastas (mover sub-rede para pasta "latentes/").
3. **Latência em cascata no frontmatter + pré-condição de ativação + auditoria vertical**,
   com checagem no verificador.

## Decisão

**Opção 3**, em quatro peças:

1. **Cascata de latência:** transição de um agente para `latente` leva sua **subárvore**
   (não-Trindade) a `latente`. A Trindade é **isenta de arrasto**: Fundador/Auditor/
   Construtor só mudam de estado por ato direto da autoridade competente (Lei Zero; ou o
   Auditor sobre o Construtor), nunca por cascata vinda de cima. A desativação do
   Construtor pelo Auditor é ato direto — e **cascateia** na sub-rede de Construção.
2. **Pré-condição de ativação:** agente da linhagem de **construção** só transita para
   `ativo` com **autorização do Auditor**, informada pela avaliação de prontidão da
   sub-rede de Auditoria (Observador). Sob escalonamento humano por ora — o ritual atual
   não muda; nada de execução autônoma (H2 gated).
3. **Auditoria vertical:** o eixo que autoriza é o mesmo que verifica — o pai (e a
   linhagem de Auditoria) audita sua subárvore. Controle num sentido só:
   auditoria → construção (ADR-0009).
4. **Enforcement:** `core/ciclo_vida.py` ganha a transição em cascata e a pré-condição
   (FASE 3.2); o verificador ganha `check_cascata()` — **nenhum `ativo` sob ancestral
   `latente`, exceto Trindade** → VERMELHO (exit 1). O estado ruim não passa verde.

## Consequências

- FASE 3.2 do PLANO_NEXUS_SEED implementa; a prova da FASE 4.3 exercita o ciclo completo
  (Observador avalia → Auditor ativa → Auditor desativa → cascata) sob a Lei Zero.
- A "lista de quem está operando" continua derivada do frontmatter (fonte única);
  nenhuma máquina de estados paralela.
- Fan-out 3 (ADR-0003) permanece intacto: cascata governa *estado*, não *estrutura*.

## Opções rejeitadas (e por quê)

- **Ativação livre / convenção (1):** é a falha da V2 — regra que só vive em doc não
  sobrevive ao primeiro atalho; operação é cara e sem portão a rede paga sem auditoria.
- **Cascata por pastas (2):** localização como verdade contradiz o canônico ("a verdade é
  o frontmatter" — SISTEMA §4; ADR-0002); mover arquivos como efeito colateral de estado
  é o tipo de acoplamento que o PROB-0003 pune.
- **Desativação sem cascata:** deixaria filhos `ativos` órfãos de governança sob um pai
  `latente` — exatamente o estado que `check_cascata()` torna vermelho.

> Nota: a ADR-0009 recebeu emenda análoga em 2026-07-02 sobre a camada de VISTA do
> isolamento (resolução por basename do Obsidian — [[Problemas/PROB-0005-obsidian-resolve-basename-cruzando-vaults]]).

## Emenda de precisão (2026-07-02, descoberta na implementação — FASE 3.2)

O enunciado do check ("nenhum `ativo` sob ancestral `latente`, exceto Trindade") ganhou
precisão ao virar código: aplicado literalmente, tornaria VERMELHO o estado canônico do
tronco — Jurista `ativo` sob Fundador `latente` —, sendo que o Fundador em repouso é o
normal do soberano (ADR-0009), não uma ordem de cascata. O invariante enforçado é:
**nenhum agente não-Trindade `ativo` sob ancestral não-operacional, com escopo até o
primeiro ancestral-Trindade (inclusive)** — a latência acima da Trindade é soberana e
não conta como cascata. Descoberta, não design novo: a decisão permanece; muda a
formalização do check (`check_cascata()`); a cascata de arrasto para nos membros da
Trindade e não desce além deles (a subárvore deles permanece sob a governança deles).

## Relacionado

[[Decisoes/ADR-0009-protocolo-de-genese-da-trindade]] · [[Decisoes/ADR-0010-heranca-cognitiva-derivada]] ·
[[Decisoes/ADR-0003-padrao-registro-agentes]] · [[Decisoes/ADR-0002-unidade-de-organizacao]] ·
[[Problemas/PROB-0003-mount-trunca-arquivo]]
