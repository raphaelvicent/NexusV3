---
tipo: status
atualizado_em: 2026-07-06
atualizado_por: auditor-agent
tags: [status, panorama]
---

# 📊 STATUS — BRAIN-NEXUS V3

> Snapshot do estado da rede. **Primeira leitura obrigatória.** Atualizado ao fechar
> cada dia. Hub único = ponto único de falha: STATUS divergir da realidade é o pior
> defeito possível (por isso o verificador checa frescor).

## 🗓️ Último dia registrado

- **Data:** 2026-07-06
- **Daily:** [[Diario/2026-07/2026-07-06]]
- **Resumo:** **PROB-0006 RESOLVIDO** — `check_tabela_derivada()` no verificador
  canônico (a projeção derivada é regenerada em memória e comparada ao frontmatter a
  cada verificação; divergência = ERRO acionável), 6 provas no rig incluindo a
  reprodução exata da colisão da PROVA 4.3 → VERMELHO; espelho descido à `seed-0001`
  por cópia de linhagem. **Avaliada a primeira descendente aplicada** (instância agro
  / Pulverizador Automático, cópia refundada da seed-0001): substrato íntegro e portão
  usado com parecer formal — desvios devolvidos à Lei Zero (identidade duplicada,
  linhagem sem registro, disseminação antecipada ao gate do RUNBOOK — **não conta como
  prova de maturidade da seed-0001**); aprendizado dela vira padrão da rede
  (`Relatorios/` com autoria — próximo tijolo). **Diretiva da Lei Zero:** a seed-0001
  é a linha viva (futura V3.1) — atualizações miram nela; a mãe segue dona do
  ferramental canônico, que desce por cópia de linhagem. **Padrão `Relatorios/`
  assentado na mesma data:** lei nascida na linha viva (ADR-0001 da seed-0001 —
  primeira ADR própria dela), `check_relatorios()` (checagem 15: autor obrigatório
  resolvendo a agente) no verificador das duas vaults, template em
  `_Templates/relatorio.md`; testes negativos provados no rig; pendência: levar o
  padrão à instância agro. **MANIFESTO da linhagem declarado** (ADR-0002 da linha
  viva, Lei Zero): o porquê da rede — o terreno onde inteligências vão morar
  localmente — gravado em `brain/MANIFESTO.md` de toda instância (cópia também aqui na
  mãe); `doc/TEORIA_SMRNC.md` copiado para a linha viva; boot da semente começa pelo
  motivo; política de herança v2 (NC≥4 carrega o MANIFESTO; bundles regenerados).

## 🗓️ Dia anterior (2026-07-02)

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

## 🚀 Próximo passo

- **Instância agro** (janela própria, Lei Zero): espelhos do ferramental
  (`check_tabela_derivada` + `check_relatorios`) e adoção do padrão de autoria nos
  relatórios existentes; rename da identidade; registro de linhagem na mãe.
- **Linha viva (seed-0001): EM CONSTRUÇÃO — tijolo P8 assentado e auditado**
  (2026-07-06): `core/acao.py` dela sedimenta toda A(n) no Historico do bloco do
  autor (identidade-por-prática automática; provas P-1/P-2/P-3). **Espelho recebido
  pela mãe** (primeira evolução de ferramental nascida na filha); pendência: espelho
  na agro. Próximo tijolo dela: **P6** (canal de comunicação com validação
  simbólica — vigilância anti-barramento). Rumo à maturidade: gestar uma `seed-0002`.
- **FASE 5** (quando couber, Lei Zero): 5.1 PROB-0001 (número do cap — segue
  bloqueante para patente); 5.2 desacoplar a seed-0001 → V3.1 oficial **na
  maturidade**. *(Nota de forma: token "NC-x/Gy" em prosa
  deste STATUS só para agentes deste tronco — evita falso positivo do
  `check_status_prosa`.)*
- [[Problemas/PROB-0001-numero-do-cap]] segue bloqueante: cap fora de qualquer patente até resolver.
- [[Agentes/Jurista]] **ativo**: auditando a estratégia de PI (mecanismos específicos, não o conceito amplo — `NEXUS_THESIS_v1` §4); volta a latente ao concluir.
