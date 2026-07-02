---
tipo: adr
id: ADR-0010
titulo: "Heranca cognitiva derivada da linhagem, projetada por NC, enforcada por construcao"
status: aceita
data: 2026-07-02
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, heranca, linhagem, nc, seed]
---

# ADR-0010 — Herança cognitiva derivada

## Contexto

O que um agente novo **recebe ao nascer**? A V2 respondia com herança-completa-copiada
(um `heranca_completa.md` por agente) — e apodreceu: cópias mantidas por agente divergem
da fonte, engordam o contexto e reintroduzem "a verdade em mais de um lugar"
([[Problemas/PROB-0002-registries-divergentes]]; BRIEFING). As peças para a resposta certa
já existem no canônico, mas soltas: [[Decisoes/ADR-0003-padrao-registro-agentes]] dá o
eixo genealógico (`criado_por`, `linhagem`) e o registro auditável (`inherited_context`);
[[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]] dá o NC como **profundidade de
carga**; [[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]] dá a disciplina de
**projeção derivada**. Esta ADR as amarra.

## Opções consideradas

1. Herança-completa-copiada por agente (modelo V2).
2. Carregar-tudo: todo agente carrega o acervo inteiro da rede.
3. Herança **derivada da linhagem + projetada por NC + enforçada por construção**, gerada
   na criação.

## Decisão

**Opção 3.** A herança cognitiva de um agente é:

- **Derivada da linhagem:** o conteúdo herdado decorre da cadeia `criado_por` e da
  `linhagem` do frontmatter (fonte única) — nunca de uma lista mantida à mão.
- **Projetada por NC:** a **profundidade** do que se carrega segue o NC do agente
  (ADR-0007 — política de carga, não campo novo). NC menor, herança mais rasa.
- **Gerada na criação:** `_Scripts/registrar_agente.py` gera o *bundle* de herança como
  **projeção derivada** (ADR-0008): marcada como derivada, regenerável, nunca editada à
  mão, nunca segunda fonte. `inherited_context` permanece o registro histórico/auditável.
- **Enforçada por construção:** o verificador ganha `check_heranca()` (FASE 3.1 do
  PLANO_NEXUS_SEED): a herança de cada agente **resolve** e é **coerente com a linhagem**;
  adulteração → VERMELHO (exit 1).

## Consequências

- A FASE 3.1 implementa o bundle derivado no `registrar_agente.py` + `check_heranca()`.
- Agente não nasce malformado nem com herança inventada; o custo de contexto passa a ser
  função do NC (economia por **carga**, não por formato — ADR-0008).
- A semente (`seed-0001/`) já nasce sob este regime; o tronco migrado é grandfathered
  ([[Decisoes/ADR-0009-protocolo-de-genese-da-trindade]]).

## Opções rejeitadas (e por quê)

- **Herança-completa-copiada (1):** a doença comprovada da V2 — cópia diverge da fonte no
  primeiro dia em que a fonte muda; contexto engorda sem função; PROB-0002 de novo.
- **Carregar-tudo (2):** ignora o NC (ADR-0007), estoura o custo de token conforme a rede
  cresce e elimina a distinção de capacidade entre agentes — herança sem projeção é ruído.
- **Herança mantida à mão por agente:** mesmo defeito da opção 1 sob outro nome — toda
  lista mantida à mão é candidata a divergir (ADR-0003, lição da lista de filhos).

## Relacionado

[[Decisoes/ADR-0003-padrao-registro-agentes]] · [[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]] ·
[[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]] · [[Decisoes/ADR-0009-protocolo-de-genese-da-trindade]] ·
[[Problemas/PROB-0002-registries-divergentes]]
