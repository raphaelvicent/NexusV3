---
tipo: adr
id: ADR-0008
titulo: "Memoria em camadas como projecoes derivadas (fonte unica, carga por NC)"
status: aceita
data: 2026-06-15
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, memoria, escala, h2, governanca]
---

# ADR-0008 — Memória em camadas como projeções derivadas

## Contexto
Discussão de economia cognitiva: à medida que o conhecimento da rede cresce, o custo em
tokens de carregar contexto cresce. Surgiu a proposta de separar a memória por **formato** —
"DNA civilizacional" em YAML/JSON (estruturado, barato) e "memória histórica" em Markdown
(narrativo), mais um "índice cognitivo".

A semente (escala) é correta, mas há dois riscos a evitar:
1. Separar por formato vira **separar a verdade**: duas fontes mantidas à mão divergem
   ([[Problemas/PROB-0002-registries-divergentes]]; o aviso do BRIEFING).
2. Confundir **armazenar** com **carregar**: o custo de token vem do que é *carregado*, não
   do formato em disco. Markdown não-carregado custa zero token.

Substrato atual: cada arquivo já é frontmatter (estruturado, lido por `core/estado.py` para
montar o C(n)) + corpo (narrativo). A camada estrutural barata **já existe**.

## Opções consideradas
1. Co-autorar "DNA" em YAML/JSON e narrativa em Markdown como **duas fontes** à mão.
2. Migrar o cânone (leis/identidade/história) para YAML/JSON para economizar tokens.
3. Manter **fonte única** (frontmatter + corpo) e tratar toda visão estruturada como
   **projeção derivada**; obter economia via **carga seletiva por NC**; construir só quando a
   escala exigir (gated).

## Decisão
**Opção 3.**

- **Fonte única.** O fato canônico vive uma vez: frontmatter (estruturado) + corpo Markdown
  (narrativo), por [[Decisoes/ADR-0002-unidade-de-organizacao]] / [[Decisoes/ADR-0003-padrao-registro-agentes]].
- **Projeções derivadas.** Toda representação estruturada (grafo de genealogia, índices,
  *bundle* de contexto por NC, exports YAML/JSON) é **gerada** do canônico, regenerável,
  marcada como derivada (cache; `_derivado/` ou gitignore), **nunca** editada à mão.
- **Economia por carga, não por formato.** O ganho vem de **carregar só o que a tarefa/NC
  exige** (a carga por NC do [[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]]), não de
  trocar o formato em disco.
- **Cânone legível.** Leis, identidade e história permanecem legíveis para humano e LLM (tese
  "o modelo é o runtime"); comprime-se a *projeção*, nunca o cânone.
- **Gated.** Não construir memória multi-camada / índice cognitivo agora (6 agentes, vault de
  alguns KB — sem problema de token). A semente concreta é a **FASE 1.1** do PLANO-0001
  (`core/estado.py --status-table`), que já deriva uma projeção do frontmatter; generalizá-la
  para emitir projeções (depois, escopadas por NC) é o caminho — quando a escala exigir.

## Consequências
- A "arquitetura de camadas" deixa de ser migração de formato e vira **disciplina de
  projeção**: uma verdade, muitas vistas derivadas.
- Nenhuma mudança de substrato agora; nenhuma regressão de interpretabilidade.
- Encaixa com o ADR-0007: a projeção pode ser escopada ao NC do agente.

## Opções rejeitadas (e por quê)
- **Opção 1 (dois formatos co-autorados):** reintroduz "a verdade em mais de um lugar" →
  divergência garantida ([[Problemas/PROB-0002-registries-divergentes]]).
- **Opção 2 (migrar o cânone p/ YAML):** troca a interpretabilidade que faz o substrato
  funcionar como programa-de-LLM por uma economia que pertence à camada de *carga*, não de
  armazenamento. Resolve o problema errado.

## Relacionado
[[Decisoes/ADR-0002-unidade-de-organizacao]] · [[Decisoes/ADR-0003-padrao-registro-agentes]] ·
[[Decisoes/ADR-0004-arquitetura-core-v3]] · [[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]] ·
[[Problemas/PROB-0002-registries-divergentes]]
