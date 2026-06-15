---
tipo: adr
id: ADR-0001
titulo: "Convenção de nomes de arquivos e pastas"
status: aceita
data: 2026-06-14
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao]
---

# ADR-0001 — Convenção de nomes de arquivos e pastas

## Contexto
No BRAIN de produção (MKR), pastas com acento (`Diário`, `Concluídas`) sofreram
mutilação Unicode ao transportar entre ambientes, quebrando os links internos
(wikilinks) que apontavam para esses nomes. O blueprint da V3 baniu acentos, mas seu
verificador deixava passar a forma NFD (combinante).

## Opções consideradas
1. Manter acentos (como o BRAIN de produção).
2. Proibir acento/cedilha/espaço em nomes; permitir só no conteúdo e em `titulo`.
3. IDs puramente numéricos sem texto no nome.

## Decisão
Opção 2, **com normalização NFC antes da checagem** (corrige o bug NFD do blueprint).
Imposta pelo verificador (exit 1). Slugs minúsculos; IDs com 4 dígitos.

## Consequências
- Links sobrevivem a qualquer transporte/ambiente.
- Perde-se legibilidade "natural" no nome — compensado por `titulo` no frontmatter.

## Opções rejeitadas (e por quê)
- **Opção 1:** é a causa comprovada da fragilidade no BRAIN de produção.
- **Opção 3:** destrói legibilidade do `git log` e do explorador. Custo alto demais.
