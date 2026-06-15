---
tipo: problema
id: PROB-0001
titulo: "Número do cap incoerente entre os documentos da V3"
status: aberto
severidade: critica
descoberto_em: 2026-06-14
resolvido_em: null
tags: [problema, v3, patente]
---

# PROB-0001 — Número do cap incoerente entre os documentos da V3

## Sintoma
O teto operacional (cap) aparece com números diferentes em três documentos canônicos
da V3 — e a frase que vai para a patente está aritmeticamente errada.

## Diagnóstico (arquivo:linha)
- `NEXUS_V3_PRINCIPIOS_FUNDAMENTAIS.md §8`: total = 1+2+6+18+54+162 = **243**.
- `TEORIA_SMRNC.md §10/§A.4`: total = 1+3+9+27+81+243 = **364**; usa "243" para o
  nível NC-0 apenas.
- `NEXUS_V3_VARREDURA_COMPARATIVA.md §6.1` (reivindicação central): escreve
  **"1-3-9-27-81 = 243"** — errado: `1+3+9+27+81 = 121`; `243 = 3⁵` é o próximo nível.

## Causa raiz
A árvore ternária pura `3ⁿ` pressupõe fan-out 3 em todo nó; a Trindade viola isso na
origem (Fundador cria só o Auditor = fan-out 1; NC-4 tem 2 membros, não 3). Modelo
fechado e topologia real não se descrevem mutuamente.

## Tentativas que falharam
- (nenhuma ainda) — registrado como aberto **deliberadamente**: não entra como fato em
  Componente/Glossário até ser decidido (precedente errado vira lei errada — FABLE A10).

## Solução
Pendente: decidir o número correto e a derivação (243 via topologia real vs. 364 via
ternária pura) e corrigir os três documentos + os `Patente_*.doc`.

## Regra de prevenção
Número de cap só pode ser citado como fato após este PROB ser resolvido. Bloqueia
qualquer depósito de patente que cite o cap.
