---
tipo: adr
id: ADR-0002
titulo: "Unidade de organização: contexto/entidade (memória de runtime)"
status: aceita
data: 2026-06-14
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, escopo]
---

# ADR-0002 — Unidade de organização do BRAIN-NEXUS V3

## Contexto
Havia uma bifurcação de escopo: o BRAIN poderia ser (a) **dev-substrato** para
*construir* a V3 (unidade = decisão/ADR, como o blueprint), ou (b) **memória de
runtime** onde os agentes da V3 *operam* (unidade = contexto/entidade, como o BRAIN de
produção MKR). A escolha define toda a estrutura de pastas.

## Opções consideradas
1. Dev-substrato (unidade = decisão).
2. Memória de runtime (unidade = contexto/entidade).
3. Dev-substrato evoluindo para runtime.

## Decisão
Opção 2 — **memória de runtime** (decisão de Lei Zero, 2026-06-14). A vault encarna a
tese SMRNC "agente é contexto": cada agente é um arquivo em `Agentes/` com ciclo de
vida no frontmatter; a vault = `C(n)`; git = sequência de `A(n)`.

## Consequências
- Estrutura por entidade/contexto, não por decisão (mas `Decisoes/` permanece como
  registro de ADRs da rede).
- **Construível agora apenas como substrato** (operado por "um modelo trocando de
  lentes"). Operação multiagente concorrente é Horizonte 2, gated no kernel V3.
- Abre questão pendente: coexistência com o message-kernel V2 (ADR futuro).

## Opções rejeitadas (e por quê)
- **Opção 1:** não atende "os agentes vão operar dentro dele".
- **Opção 3:** adia a decisão de unidade; preferimos comprometer a estrutura agora e
  registrar a evolução como mudança explícita se necessário.
