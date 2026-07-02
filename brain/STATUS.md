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
  stale do PROB-0003). **FASE 2 concluída na mesma data** (commit pendente): as três
  ADRs de fundamento da semente formalizadas com opções rejeitadas —
  [[Decisoes/ADR-0009-protocolo-de-genese-da-trindade|ADR-0009]] (gênese; portão na
  ativação), [[Decisoes/ADR-0010-heranca-cognitiva-derivada|ADR-0010]] (herança derivada)
  e [[Decisoes/ADR-0011-governanca-por-latencia-em-cascata|ADR-0011]] (cascata/auditoria
  vertical) — INDEX regenerado; "Decisões recentes" deduplicada para ponteiro ao índice.
  **FASE 3 concluída na mesma data** (commit pendente): mecanismos no core — herança
  derivada (`registrar_agente.py` gera bundle em `_Derivado/`, campo `heranca: derivada`,
  política `heranca_esperada()` como fonte única; `check_heranca()`) e cascata/portão
  (`ciclo_vida`: `--autorizado-por`, cascata com Trindade isenta de arrasto, guarda
  anti-truncamento do PROB-0003; `check_cascata()`); **emenda de precisão na ADR-0011**
  (escopo até o primeiro ancestral-Trindade); **10 provas no rig** (mecanismo + teste
  negativo por mecanismo); tronco grandfathered, verde com 14 checks. Sem H2.
  **FASE 4.1 concluída na mesma data** (commit pendente): layout isolado da
  **`seed-0001/`** — `brain/` pré-gênese (STATUS próprio, `_Scripts`/`_Templates`
  próprios) + `core/` irmão (cópia fina); `--vault` no `core.estado` canônico =
  observação **read-only** (recusa projeções por construção); **5 provas de
  isolamento** (canônico cego e inalterado; semente com verde e core próprios).
  **FASES 4.2 e 4.3 concluídas e GATE 4 FECHADO** na mesma data: gênese pelo Fundador
  (Bloco II, sob a Lei Zero — **auditada: aprovada**), Observador criado pelo Auditor
  da semente, e a **PROVA** executada sob escalonamento humano — recusa do portão ao
  vivo → parecer de prontidão do Observador → ativação do Construtor autorizada →
  desativação; verificador da semente 0 erros nas duas rodadas; ancestral observou
  read-only (4 agentes, 2 ativos ao fim). **Primeira colisão real** capturada pela
  prova: tabela derivada stale sem detecção →
  [[Problemas/PROB-0006-projecao-derivada-diverge-sem-deteccao]] (aberto — é o
  próximo tijolo). [[Problemas/PROB-0005-obsidian-resolve-basename-cruzando-vaults]]
  (vista do grafo) aberto e resolvido no dia.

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

## 📐 Decisões

Lista única e **derivada**: [[Decisoes/INDEX]] (fonte = frontmatter de cada ADR;
regenerar: `python -m core.estado --adr-index`). Fundamento da semente:
[[Decisoes/ADR-0009-protocolo-de-genese-da-trindade|ADR-0009]] ·
[[Decisoes/ADR-0010-heranca-cognitiva-derivada|ADR-0010]] ·
[[Decisoes/ADR-0011-governanca-por-latencia-em-cascata|ADR-0011]].

## 🐞 Problemas abertos

| ID | Título | Severidade |
|----|--------|-----------|
| [[Problemas/PROB-0001-numero-do-cap]] | Número do cap incoerente entre docs V3 | crítica |
| [[Problemas/PROB-0002-registries-divergentes]] | Dois registries divergentes na V2 | alta |
| [[Problemas/PROB-0003-mount-trunca-arquivo]] | Read-modify-write sobre mount trunca arquivo (perda de dados) | alta |
| [[Problemas/PROB-0006-projecao-derivada-diverge-sem-deteccao]] | Projeção derivada diverge do frontmatter sem detecção | alta |

## 🚀 Próximo passo

- **Tijolo escolhido pela primeira colisão** (PROVA 4.3 →
  [[Problemas/PROB-0006-projecao-derivada-diverge-sem-deteccao]]): `check_tabela_derivada()`
  no verificador (regenera a projeção em memória e compara com o bloco entre
  marcadores; divergência = ERRO), com teste negativo; espelhar na semente. **Não é
  H2** — a colisão pediu um check, não serialização.
- **FASE 5** (quando couber, Lei Zero): 5.1 PROB-0001 (número do cap — segue
  bloqueante para patente); 5.2 desacoplar a semente → V3.1 oficial **só na
  maturidade** (apta a gestar seed-0002).
- **Semente**: com o fix espelhado, começa a construção sob o DNA dela (Auditoria de
  pé; Construtor latente sob o portão). *(Nota de forma: token "NC-x/Gy" em prosa
  deste STATUS só para agentes deste tronco — evita falso positivo do
  `check_status_prosa`.)*
- [[Problemas/PROB-0001-numero-do-cap]] segue bloqueante: cap fora de qualquer patente até resolver.
- [[Agentes/Jurista]] **ativo**: auditando a estratégia de PI (mecanismos específicos, não o conceito amplo — `NEXUS_THESIS_v1` §4); volta a latente ao concluir.
