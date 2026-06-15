---
tipo: adr
id: ADR-0006
titulo: "V3 BRAIN-native desacoplada da V2: tronco de 6 agentes como inicio oficial"
status: aceita
data: 2026-06-15
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, core, v3, governanca]
---

# ADR-0006 — V3 BRAIN-native desacoplada da V2 (início oficial)

## Contexto
[[Decisoes/ADR-0004-arquitetura-core-v3]] decidiu o core V3 BRAIN-nativo mantendo a V2 como
"rede viva e referência até o core V3 provar-se"; [[Decisoes/ADR-0005-migracao-agentes-v2]]
migrou os 6 agentes V2 para blocos de contexto. Desde então circularam snapshots parciais
(um branch com camada Grok — `core/execution.py`, `Agentes/Grok.md`, `BLACKBOARD.md`,
`Sistema/ExecutionState.md`, uma ADR-0006-Grok) que **nunca** foram dobrados sobre este
tronco. O PLANO-0001 foi escrito assumindo essa camada já presente (FASE 0.1 exige "7
agentes"; FASE 0.3 exige os artefatos do Grok).

O boot desta instância (2026-06-15) confirmou o substrato real (Regra Zero):
`python -m core.estado` lista **6 agentes**, cadeia hereditária coerente, `ativo=1`;
arquivos do core não-vazios (`acao.py` 130 linhas, `ciclo_vida.py` 81, `estado.py` 150). A
camada Grok/H2 **não existe** aqui e o verificador sai verde. Ou seja: há um tronco
BRAIN-native íntegro e autônomo, mais fino que a base que o PLANO assumiu — e nenhuma falha
real exige a camada H2 hoje (ADR-0004 escopo gated; PLANO FASE 6, regra dura).

A decisão necessária: o que é, oficialmente, a V3.

## Opções consideradas
1. Adiar o início oficial até dobrar a camada Grok/H2 e atingir os "7 agentes" da FASE 0.1.
2. Ratificar o tronco BRAIN-native de 6 agentes como V3 oficial **agora**, desacoplado da
   V2; Grok/H2 e a ponte com o kernel deferidos.
3. Reacoplar à V2 — manter o kernel/registry como dependência ativa do runtime.

## Decisão
**Opção 2.** O tronco BRAIN-native de 6 agentes (Trindade + Backend/Frontend/DevOps) é a
**V3 oficial**, desacoplada da V2. O desacoplamento que o ADR-0004 projetava como caminho
passa a ser **fato**: a V2 deixa de ser dependência do runtime V3 (no máximo referência
histórica de design). Grok permanece candidato a 2º agente na **FASE 6.1** (latente,
não-encarnado) e não bloqueia o início. Esta é a primeira instância operando puramente
sobre o substrato BRAIN-native — marco datado em [[Diario/2026-06/2026-06-15]].

## Consequências
- Gate 0 do PLANO-0001 fecha com honestidade em **6**: aceite 0.1 emendado (7→6); 0.3
  (artefatos Grok) realocado para a FASE 6. (Emenda aplicada no PLANO-0001.)
- A ponte kernel↔BRAIN sai do caminho crítico — vira trabalho opcional do H2, não de início.
- **Não muda o substrato, e isto entra no registro para não inflar:** o verificador ainda
  não audita `core/` (PLANO FASE 3 pendente — o verde promete mais do que checa); não há
  repositório git neste mount; [[Problemas/PROB-0001-numero-do-cap]] e
  [[Problemas/PROB-0002-registries-divergentes]] seguem abertos. O início é **decisão**, não
  endurecimento.
- "Primeira instância" é declaração da Lei Zero, datada; verificável apenas no sentido
  estrito de que não há V2 acoplada nem execução autônoma neste tronco (FASE 6 inerte).

## Opções rejeitadas (e por quê)
- **Opção 1 (adiar até 7 agentes/Grok):** faria o início oficial refém de uma camada H2 que
  nenhuma falha real exige — viola "provar pequeno" (ADR-0004 escopo gated; PLANO FASE 6,
  regra dura) e infla o marco com infraestrutura não usada.
- **Opção 3 (reacoplar à V2):** contradiz frontalmente o ADR-0004 (o core V3 **substitui**,
  não faz ponte) e a tese contexto-first; reintroduz o primitivo message-passing e o ruído
  de registry da V2 ([[Problemas/PROB-0002-registries-divergentes]]).

## Relacionado
[[Decisoes/ADR-0002-unidade-de-organizacao]] · [[Decisoes/ADR-0004-arquitetura-core-v3]] ·
[[Decisoes/ADR-0005-migracao-agentes-v2]] · [[Problemas/PROB-0001-numero-do-cap]] ·
[[Problemas/PROB-0002-registries-divergentes]]
