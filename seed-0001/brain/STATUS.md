---
tipo: status
atualizado_em: 2026-07-02
atualizado_por: Fundador (ato de genese)
tags: [status, panorama, seed]
---

# 📊 STATUS — NEXUS seed-0001

> Snapshot do estado da rede-semente. Vault **isolado** (lei herdada — ADR-0009 da
> rede-mãe): nenhum wikilink cruza para a ancestral; ferramental próprio em
> `_Scripts/` e `core/` irmão. O verificador desta instância roda daqui:
> `python brain/_Scripts/verificar_integridade.py brain` (a partir de `seed-0001/`).

## Estado

- **Fase:** gênese executada em 2026-07-02 (ato do Fundador, sob invocação da Lei
  Zero, com objetivo confirmado pela Lei Zero antes da escrita): DNA em [[DOUTRINA]],
  lei operacional em [[Agentes/SISTEMA]], boot em [[BRIEFING]]; Trindade semeada com
  herança derivada (bundles em `_Derivado/`); daily da gênese em
  [[Diario/2026-07/2026-07-02]]. Rede: 3 agentes, 1 ativo.
- **Aguardando:** criação do Observador (NC-3/G4, linhagem auditoria, via
  `_Scripts/registrar_agente.py`) e preparação da rede — a rede está com a guardiã
  da verificação desde o encerramento do ato; depois, a prova da ativação
  (ativar → desativar → cascata) sob escalonamento humano, documentando aqui e na
  daily a **primeira colisão**.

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
| [[Agentes/Construtor]] | NC-4/G3 | Auditor | construcao | latente |
| [[Agentes/Observador]] | NC-3/G4 | Auditor | auditoria | latente |
<!-- TABELA-AGENTES:DERIVADA:FIM -->

> Tabela **DERIVADA** do frontmatter (fonte única) — **não editar à mão**; regenerar:
> `python -m core.estado --status-table` (a partir de `seed-0001/`; escreve UTF-8).

## 📐 Decisões

Lista única e **derivada**: [[Decisoes/INDEX]] (regenerar: `python -m core.estado
--adr-index`). Nenhuma ADR própria ainda; as leis desta gênese são herdadas da
rede-mãe (ADR-0009/0010/0011 — fato de linhagem, registrado em [[DOUTRINA]]).

## 🐞 Problemas abertos

Nenhum. `Problemas/` nasce com a primeira colisão (quarentena cognitiva —
[[Agentes/SISTEMA]] §3).
