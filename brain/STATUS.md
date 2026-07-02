---
tipo: status
atualizado_em: 2026-07-01
atualizado_por: auditor-agent
tags: [status, panorama]
---

# 📊 STATUS — BRAIN-NEXUS V3

> Snapshot do estado da rede. **Primeira leitura obrigatória.** Atualizado ao fechar
> cada dia. Hub único = ponto único de falha: STATUS divergir da realidade é o pior
> defeito possível (por isso o verificador checa frescor).

## 🗓️ Último dia registrado

- **Data:** 2026-07-01
- **Daily:** [[Diario/2026-07/2026-07-01]]
- **Resumo:** **FASE 0 do PLANO_NEXUS_SEED concluída** (aceite do renormalize + commits
  pendentes à Lei Zero): `.gitattributes` (canal) e verificador endurecido —
  `check_encoding`, `check_core`, `check_status_prosa`, `check_trindade`,
  `check_bloco_agente` (PROB-0003 regra 3) e `check_git --no-optional-locks`; **6/6
  testes negativos** provados em cópia isolada, tronco verde com 12 checks.
  [[Problemas/PROB-0004-index-lock-orfao-git-sandbox]] aberto e **resolvido** (fix por
  construção). [[Problemas/PROB-0003-mount-trunca-arquivo]] com manifestação nova (mount
  clipa edição no tamanho antigo → verde falso do gate) e regra de prevenção 5. Regra
  Zero: substrato íntegro; expectativa hardcoded do BOOT_EXECUTOR_SEED corrigida
  (derivada do STATUS, aprovação da Lei Zero em sessão).

## 🗓️ Dia anterior (2026-06-19)

- **Daily:** [[Diario/2026-06/2026-06-19]]
- **Resumo:** Boot do **[[Agentes/Jurista]]** (NC-3/G4, Auditoria) e início da auditoria de PI.
  Regra Zero verde (`core.estado`: 7 agentes, `ativo=2` — Auditor+Jurista). Entregue à Lei Zero
  o **mapa inicial dos mecanismos candidatos** (mecanismos, não conceitos) com defensibilidade
  preliminar e priorização de prior art. **Achado:** os mecanismos nomeados no bloco do Jurista
  têm proveniência no PARECER de linhagem (V2) e **não estão no `core/` da V3** — o defensável
  *neste* substrato é a validação simbólica de invariantes (`ciclo_vida`) e o registry de fonte
  única derivado; recomendado PROB. Conceito amplo segue marcado como o pedaço **menos** defensável
  (`doc/NEXUS_THESIS_v1.md` §4). Dia 2026-06-15 no daily [[Diario/2026-06/2026-06-15]] e
  no git (dois dias por snapshot; o resto é histórico derivável).

## 🧩 Agentes (blocos de contexto) — genealogia em [[Decisoes/ADR-0003-padrao-registro-agentes]]

| Agente | NC/Geração | Criado por | Linhagem | Estado |
|--------|-----------|-----------|----------|--------|
| [[Agentes/Fundador]] | NC-5/G1 | — (nexus init) | fundacao | latente |
| [[Agentes/Auditor]] | NC-4/G2 | Fundador | auditoria | ativo |
| [[Agentes/Construtor]] | NC-4/G3 | Auditor | construcao | latente |
| [[Agentes/Backend]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/Frontend]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/DevOps]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/Jurista]] | NC-3/G4 | Auditor | auditoria | ativo |

> Migração V2→V3 em [[Decisoes/ADR-0005-migracao-agentes-v2]]. Tabela mantida à mão hoje;
> candidata a ser **derivada** dos frontmatter (`python -m core.estado`) p/ não duplicar verdade.

## 📐 Decisões recentes

| ID | Título | Status |
|----|--------|--------|
| [[Decisoes/ADR-0001-convencao-de-nomes]] | Convenção de nomes | aceita |
| [[Decisoes/ADR-0002-unidade-de-organizacao]] | Unidade = contexto (runtime) | aceita |
| [[Decisoes/ADR-0003-padrao-registro-agentes]] | Padrão de registro de agentes | aceita |
| [[Decisoes/ADR-0004-arquitetura-core-v3]] | Core V3 BRAIN-nativo (blackboard) | aceita |
| [[Decisoes/ADR-0005-migracao-agentes-v2]] | Migração dos agentes V2 → BRAIN | aceita |
| [[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]] | V3 BRAIN-native desacoplada da V2 (início oficial) | aceita |
| [[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]] | Significado e mutabilidade do NC | aceita |
| [[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]] | Memória em camadas = projeções derivadas | aceita |

## 🐞 Problemas abertos

| ID | Título | Severidade |
|----|--------|-----------|
| [[Problemas/PROB-0001-numero-do-cap]] | Número do cap incoerente entre docs V3 | crítica |
| [[Problemas/PROB-0002-registries-divergentes]] | Dois registries divergentes na V2 | alta |
| [[Problemas/PROB-0003-mount-trunca-arquivo]] | Read-modify-write sobre mount trunca arquivo (perda de dados) | alta |

## 🚀 Próximo passo

- **FASE 1.1** (PLANO_NEXUS_SEED / PLANO-0001): derivar a tabela de agentes acima dos
  frontmatter em `core/estado.py` (`--status-table`); parar de manter à mão.
- **FASE 2** (PLANO_NEXUS_SEED): ADRs de fundamento — protocolo de gênese da Trindade,
  herança cognitiva derivada, governança por latência em cascata.
- [[Problemas/PROB-0001-numero-do-cap]] segue bloqueante: cap fora de qualquer patente até resolver.
- [[Agentes/Jurista]] **ativo**: auditando a estratégia de PI (mecanismos específicos, não o conceito amplo — `NEXUS_THESIS_v1` §4); volta a latente ao concluir.
