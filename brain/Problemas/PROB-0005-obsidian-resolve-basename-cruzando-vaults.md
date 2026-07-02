---
tipo: problema
id: PROB-0005
titulo: "Obsidian resolve wikilink ambiguo por basename e cruza vaults aninhadas (V3 x seed-0001)"
status: resolvido
severidade: media
descoberto_em: 2026-07-02
resolvido_em: 2026-07-02
tags: [problema, isolamento, obsidian, seed, grafo]
---

# PROB-0005 — Resolução por basename do Obsidian cruza vaults aninhadas

## Sintoma

Com a gênese da `seed-0001/` commitada, o grafo da vault-raiz do Obsidian mostrou
**arestas ligando a V3 à V3.1** — violando o aceite do PLANO_NEXUS_SEED §2.3 / FASE 4.1
("dois clusters desconexos; nenhum wikilink cruza"). Percebido pela Lei Zero.

## Diagnóstico

- **Nenhum link textual cruza**: varredura nas duas direções (HEAD) — zero wikilinks da
  ancestral contendo `seed-0001`, zero wikilinks da semente apontando para fora dela.
  O *substrato* está isolado; os verificadores de ambas seguem verdes.
- A conexão é da **camada de vista**: a vault-raiz do Obsidian é a raiz do repositório,
  e o resolvedor de wikilink resolve linktext ambíguo por basename/sufixo. As duas redes
  compartilham **9 nomes canônicos por design** (`STATUS`, `BRIEFING`, `DOUTRINA`,
  `Agentes/SISTEMA`, `Agentes/Fundador|Auditor|Construtor`, `Decisoes/INDEX`, daily do
  dia) — para cada linktext ambíguo o Obsidian escolhe UM arquivo, às vezes do outro
  cluster → aresta cruzada no grafo.

## Causa raiz

Suposição incorreta no desenho da FASE 4.1 (descoberta, não redecisão): "isolamento por
caminho" garante o ferramental (verificadores/`core` miram vaults distintas), mas **não**
governa o resolvedor do Obsidian, que opera por basename sobre a vault-raiz inteira.
Nomes duplicados são inevitáveis — a semente herda o cânone de nomes de propósito.

## Solução

- **Exclusão explícita da instância aninhada na vault-raiz**: `.obsidian/app.json` ganha
  `userIgnoreFilters: ["seed-0001/"]` (equivale a Settings → Files and links → Excluded
  files). O grafo/busca/resolução da raiz passam a ver só a ancestral.
- A semente é navegada como **vault própria** (`seed-0001/` aberta no Obsidian — a config
  dela já existe). Cada vault fica internamente consistente.
- **Nenhum link foi alterado** — deliberado: prefixar links da semente com o caminho da
  pasta quebraria o desacoplamento futuro (FASE 5.2: mover `seed-0001/` para fora +
  `git init` não pode quebrar link nenhum).

## Regra de prevenção

1. Toda instância aninhada nova (`seed-0002/`, ...) entra em `userIgnoreFilters` da
   vault-raiz **no ato do layout** (passo da FASE 4.1 do protocolo).
2. Links de uma instância **nunca** ganham prefixo da pasta da instância (quebra o
   desacoplamento por movimentação — lição do PLANO §2.4).
3. Isolamento tem duas camadas e as duas se verificam: substrato (varredura de links
   textuais — automatizável) e vista (resolução do Obsidian — exclusão explícita).

Relacionado: [[Decisoes/ADR-0009-protocolo-de-genese-da-trindade]] (emenda de 2026-07-02).
