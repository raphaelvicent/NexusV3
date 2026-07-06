---
tipo: status
atualizado_em: 2026-07-06
atualizado_por: Construtor (linha viva)
tags: [status, panorama, seed]
---

# 📊 STATUS — NEXUS seed-0001

> Snapshot do estado da rede-semente. Vault **isolado** (lei herdada — ADR-0009 da
> rede-mãe): nenhum wikilink cruza para a ancestral; ferramental próprio em
> `_Scripts/` e `core/` irmão. O verificador desta instância roda daqui:
> `python brain/_Scripts/verificar_integridade.py brain` (a partir de `seed-0001/`).

## Estado

- **Fase:** gênese (ato do Fundador) **e PROVA 4.3 executadas em 2026-07-02**. A prova,
  sob escalonamento humano: recusa do portão demonstrada → parecer de prontidão do
  Observador → ativação do Construtor autorizada pelo Auditor → desativação (cascata
  trivial — sub-rede de construção vazia). A(n) completas na daily
  [[Diario/2026-07/2026-07-02]]. Rede: 4 agentes, 3 ativos (Auditor, Observador,
  Construtor).
- **Construção iniciada (2026-07-06).** Parecer de prontidão do Observador: **APTO**
  nos dois eixos (substrato verde; lacunas reais em P6/P7/P8 são objeto da
  construção, não pré-condições) → ativação do Construtor autorizada pelo Auditor
  (portão — lei herdada ADR-0011) → primeira A(n) do Construtor: guarda da
  construção assumida e **plano de construção proposto** à Lei Zero (vira ADR
  própria após o aval; nada construído além do plano). A(n) completas na daily
  [[Diario/2026-07/2026-07-06]].
- **Primeira colisão: fechada** (2026-07-06). O fix chegou pela linhagem
  (`check_tabela_derivada` no verificador — a tabela derivada é comparada ao
  frontmatter a cada verificação; divergência = ERRO). A colisão de 2026-07-02 não
  pode mais se repetir em silêncio. **Diretiva da Lei Zero:** esta instância é a
  linha viva — as atualizações da rede passam a nascer aqui (futura V3.1).
- **Tijolo P8 assentado** (2026-07-06, Construtor — primeiro da
  [[Decisoes/ADR-0003-plano-de-construcao-oito-propriedades|ADR-0003]]): emenda
  mínima ao `core/acao.py` — toda A(n) espelha linha datada no 'Historico' do bloco
  do agente autor (identidade-por-prática sedimenta sozinha; guarda anti-truncamento
  do PROB-0003 da rede-mãe reusada; LF explícito). Provas P-1 (positiva) e P-2
  (negativa) em cópia temporária; P-3 dogfooding na vault real — A(n) e detalhes na
  daily [[Diario/2026-07/2026-07-06]]. **Pendência de linhagem:** espelhar a emenda
  na rede-mãe e na instância agro (ferramental compartilhado; ato da Lei Zero).
- **Próximo: tijolo P6** ([[Decisoes/ADR-0003-plano-de-construcao-oito-propriedades|ADR-0003]]):
  `core/mensagem.py` mínimo com validação simbólica de canal (nunca virar
  barramento); depois P7 — um tijolo por sessão, verde antes do commit, rumo à
  maturidade ([[DOUTRINA]]): gestar uma `seed-0002`.

## Propósito desta instância

Fonte única: o DNA em [[DOUTRINA]] (estabelecido no ato de gênese; objetivo
confirmado pela Lei Zero em 2026-07-02) — construir-se a si mesma como a NEXUS V3.1;
critério de maturidade: gestar uma `seed-0002` pelo mesmo protocolo, verde na
descendente.

## 🧩 Agentes (blocos de contexto)

<!-- TABELA-AGENTES:DERIVADA:INICIO -->
| Agente | NC/Geração | Criado por | Linhagem | Estado |
|--------|-----------|-----------|----------|--------|
| [[Agentes/Fundador]] | NC-5/G1 | — (nexus init) | fundacao | latente |
| [[Agentes/Auditor]] | NC-4/G2 | Fundador | auditoria | ativo |
| [[Agentes/Construtor]] | NC-4/G3 | Auditor | construcao | ativo |
| [[Agentes/Observador]] | NC-3/G4 | Auditor | auditoria | ativo |
<!-- TABELA-AGENTES:DERIVADA:FIM -->

> Tabela **DERIVADA** do frontmatter (fonte única) — **não editar à mão**; regenerar:
> `python -m core.estado --status-table` (a partir de `seed-0001/`; escreve UTF-8).

## 📐 Decisões

Lista única e **derivada**: [[Decisoes/INDEX]] (regenerar: `python -m core.estado
--adr-index`). Leis próprias da linha viva:
[[Decisoes/ADR-0001-relatorios-pasta-operacional-com-autoria|ADR-0001]] (`Relatorios/`
com autoria rastreável) ·
[[Decisoes/ADR-0002-manifesto-e-teoria-heranca-civilizacional|ADR-0002]]
([[MANIFESTO]] + `doc/TEORIA_SMRNC.md` em toda instância; boot começa pelo motivo) ·
[[Decisoes/ADR-0003-plano-de-construcao-oito-propriedades|ADR-0003]] (**o plano de
construção inteiro no substrato** — oito propriedades com evidência/lacuna/tijolo;
ordem P8→P6→P7; executável em partes por qualquer sessão).
As leis da gênese seguem herdadas da rede-mãe (ADR-0009/0010/0011 — fato de linhagem,
registrado em [[DOUTRINA]]).

## 🐞 Problemas abertos

Nenhum **próprio**: a primeira colisão (2026-07-02, PROVA 4.3 — tabela derivada stale
sem detecção) tem causa-raiz no ferramental herdado e está registrada na rede-mãe
(PROB-0006 de lá; referência textual — vaults não se linkam). O fato vive na daily
[[Diario/2026-07/2026-07-02]]. `Problemas/` desta instância nasce com a primeira
colisão de causa própria (quarentena cognitiva — [[Agentes/SISTEMA]] §3).
