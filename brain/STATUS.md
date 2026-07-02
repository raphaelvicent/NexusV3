---
tipo: status
atualizado_em: 2026-07-02
atualizado_por: auditor-agent
tags: [status, panorama]
---

# 📊 STATUS — BRAIN-NEXUS V3

> Snapshot do estado da rede. **Primeira leitura obrigatória.** Atualizado ao fechar
> cada dia. Hub único = ponto único de falha: STATUS divergir da realidade é o pior
> defeito possível (por isso o verificador checa frescor).

## 🗓️ Último dia registrado

- **Data:** 2026-07-02
- **Daily:** [[Diario/2026-07/2026-07-02]]
- **Resumo:** **FASE 1 do PLANO_NEXUS_SEED concluída** (commit pendente à Lei Zero) —
  motor de derivação: tabela de agentes do STATUS **derivada do frontmatter**
  (`python -m core.estado --status-table`, marcadores `TABELA-AGENTES:DERIVADA`, ordem
  genealógica) e motor comum de projeções (`escrever_projecao`/`substituir_bloco`,
  UTF-8, falha-alto sem marcadores; `--adr-index` refatorado, INDEX idêntico). Provas no
  rig do HEAD (6/6): gerada==frontmatter, idempotência, derivação real, tamper na tabela
  → `check_status_prosa` VERMELHO → regeneração cura, marcadores ausentes → exit 1.
  Método novo: verificação em sandbox via rig de `git archive HEAD` (imune ao mount
  stale do PROB-0003).

## 🗓️ Dia anterior (2026-07-01)

- **Daily:** [[Diario/2026-07/2026-07-01]]
- **Resumo:** **FASE 0 concluída e commitada** (6 eventos no log, com a impureza do
  1ed8645 documentada): canal endurecido (`.gitattributes`, `--no-optional-locks`,
  gitignore de ruído) e verificador com 12 checagens (encoding, core, prosa do STATUS,
  Trindade, bloco de agente), **6/6 testes negativos** provados.
  [[Problemas/PROB-0004-index-lock-orfao-git-sandbox]] resolvido por construção;
  [[Problemas/PROB-0003-mount-trunca-arquivo]] manifestação nova + regra 5; SISTEMA §6
  endurecido; BOOT_EXECUTOR_SEED e RUNBOOK_SEED sem contagem hardcoded. Dia 2026-06-19
  no daily [[Diario/2026-06/2026-06-19]] (dois dias por snapshot; o resto é histórico
  derivável).

## 🧩 Agentes (blocos de contexto) — genealogia em [[Decisoes/ADR-0003-padrao-registro-agentes]]

<!-- TABELA-AGENTES:DERIVADA:INICIO -->
| Agente | NC/Geração | Criado por | Linhagem | Estado |
|--------|-----------|-----------|----------|--------|
| [[Agentes/Fundador]] | NC-5/G1 | — (nexus init) | fundacao | latente |
| [[Agentes/Auditor]] | NC-4/G2 | Fundador | auditoria | ativo |
| [[Agentes/Construtor]] | NC-4/G3 | Auditor | construcao | latente |
| [[Agentes/Backend]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/DevOps]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/Frontend]] | NC-3/G4 | Construtor | construcao | latente |
| [[Agentes/Jurista]] | NC-3/G4 | Auditor | auditoria | ativo |
<!-- TABELA-AGENTES:DERIVADA:FIM -->

> Tabela **DERIVADA** do frontmatter (fonte única; ADR-0008; FASE 1.1) — **não editar à
> mão**; regenerar: `python -m core.estado --status-table` (escreve UTF-8). Migração
> V2→V3 em [[Decisoes/ADR-0005-migracao-agentes-v2]].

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

- **FASE 2** (PLANO_NEXUS_SEED): as três ADRs de fundamento — 2.1 protocolo de gênese da
  Trindade (portão na ativação; eixo assimétrico), 2.2 herança cognitiva derivada,
  2.3 governança por latência em cascata. Números atribuídos na aceitação.
- [[Problemas/PROB-0001-numero-do-cap]] segue bloqueante: cap fora de qualquer patente até resolver.
- [[Agentes/Jurista]] **ativo**: auditando a estratégia de PI (mecanismos específicos, não o conceito amplo — `NEXUS_THESIS_v1` §4); volta a latente ao concluir.
