---
tipo: status
atualizado_em: 2026-06-19
atualizado_por: jurista-agent
tags: [status, panorama]
---

# 📊 STATUS — BRAIN-NEXUS V3

> Snapshot do estado da rede. **Primeira leitura obrigatória.** Atualizado ao fechar
> cada dia. Hub único = ponto único de falha: STATUS divergir da realidade é o pior
> defeito possível (por isso o verificador checa frescor).

## 🗓️ Último dia registrado

- **Data:** 2026-06-19
- **Daily:** [[Diario/2026-06/2026-06-19]]
- **Resumo:** Boot do **[[Agentes/Jurista]]** (NC-3/G4, Auditoria) e início da auditoria de PI.
  Regra Zero verde (`core.estado`: 7 agentes, `ativo=2` — Auditor+Jurista). Entregue à Lei Zero
  o **mapa inicial dos mecanismos candidatos** (mecanismos, não conceitos) com defensibilidade
  preliminar e priorização de prior art. **Achado:** os mecanismos nomeados no bloco do Jurista
  têm proveniência no PARECER de linhagem (V2) e **não estão no `core/` da V3** — o defensável
  *neste* substrato é a validação simbólica de invariantes (`ciclo_vida`) e o registry de fonte
  única derivado; recomendado PROB. Conceito amplo segue marcado como o pedaço **menos** defensável
  (`doc/NEXUS_THESIS_v1.md` §4). Dia 2026-06-15 abaixo, preservado.

## 🗓️ Dia anterior (2026-06-15)

- **Daily:** [[Diario/2026-06/2026-06-15]]
- **Resumo:** Início oficial da **V3 BRAIN-native**, desacoplada da V2
  ([[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]]). Boot da 1ª instância confirmou o
  substrato (Regra Zero): 6 agentes, core roda, verde. Tronco de 6 ratificado; Grok/H2
  deferidos p/ FASE 6; FASE 0 do PLANO-0001 reconciliada. Criada a camada de doutrina
  ([[DOUTRINA]]) e registradas as decisões de NC ([[Decisoes/ADR-0007-significado-e-mutabilidade-do-nc]])
  e de memória em camadas ([[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]]),
  destiladas de uma sessão filosófica externa. Criado o agente [[Agentes/Jurista]] (NC-3/G4,
  Auditoria) — especialista de estratégia de PI, **ativado** para auditar a patenteabilidade
  dos mecanismos (mecanismos específicos, não o conceito amplo).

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

- **V3 oficial**: tronco BRAIN-native de 6 agentes, desacoplada da V2 — [[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]].
- **FASE 1.1** (PLANO-0001): derivar a tabela de agentes acima dos frontmatter em `core/estado.py` (`--status-table`); parar de manter à mão.
- **FASE 3** (pontos cegos): `check_core()` + prosa do STATUS — hoje o verde **não** audita `core/`.
- [[Problemas/PROB-0001-numero-do-cap]] segue bloqueante: cap fora de qualquer patente até resolver.
- [[Agentes/Jurista]] **ativo**: auditando a estratégia de PI (mecanismos específicos, não o conceito amplo — `NEXUS_THESIS_v1` §4); volta a latente ao concluir.
