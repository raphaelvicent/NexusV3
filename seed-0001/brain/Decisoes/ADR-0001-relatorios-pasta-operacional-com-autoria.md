---
tipo: adr
id: ADR-0001
titulo: "Relatorios/ como pasta operacional padrao — saidas derivadas com autoria rastreavel"
status: aceita
data: 2026-07-06
decisor: [Raphael (Lei Zero), Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, relatorios, autoria, padrao-da-rede]
---

# ADR-0001 — `Relatorios/`: saídas derivadas com autoria rastreável

> Primeira ADR própria desta instância — e primeira lei da rede **nascida na linha
> viva** (diretiva da Lei Zero de 2026-07-06): a rede-mãe recebe espelho; as
> descendentes adotam pela linhagem.

## Contexto

A primeira descendente aplicada (instância agro / Pulverizador Automático) descobriu
na prática a necessidade: relatórios para público externo estavam nascendo **fora do
substrato** — sem verificação, sem rastreio, sem história. Ela criou uma pasta
`Relatorios/` própria (ADR-0005 dela; referência textual — vaults não se linkam) e a
avaliação da rede-mãe (daily de 2026-07-06 de lá) devolveu o aprendizado à linhagem:
**isso deve ser padrão da rede**. A Lei Zero acrescentou o requisito de
**rastreabilidade**: todo relatório ligado ao agente que o criou.

## Opções consideradas

1. Relatórios fora do substrato (arquivos soltos, e-mail, docs externos).
2. Autoria em prosa livre no corpo do relatório.
3. Sub-pastas por agente (`Relatorios/<Agente>/...`).
4. **Pasta operacional `Relatorios/` + frontmatter com `autor:` obrigatório +
   enforcement no verificador (escolhida).**

## Decisão

**Opção 4**, em cinco peças:

1. **`Relatorios/` é pasta operacional do padrão da rede.** Toda saída para público
   externo (relatório, parecer para terceiros, escopo, resumo executivo) nasce
   **dentro do substrato**, em Markdown. A pasta entra na auditoria de links
   automaticamente (a lista de pastas operacionais é derivada da estrutura — lei
   herdada da linhagem).
2. **Tipo canônico `relatorio`**, com frontmatter obrigatório: `tipo: relatorio`,
   `titulo`, **`autor:` = nome de um agente existente da rede** (o eixo de
   rastreabilidade), `data:` AAAA-MM-DD, `publico:` (interno | externo), `tags`.
3. **Relatório é saída DERIVADA**: comunica o que o substrato já registra (dailies,
   ADRs, STATUS); não é fonte de verdade nova. Divergência entre relatório e
   substrato resolve-se a favor do substrato.
4. **Enforcement por construção**: `check_relatorios()` no verificador — `tipo`
   errado, `autor` vazio/placeholder/fantasma ou `data` inválida = **ERRO** (exit 1).
5. **Conduta**: gerar relatório é A(n) — o agente autor registra na daily do dia
   (`core.acao`), fechando o rastro: frontmatter diz *quem*, daily diz *quando e por
   quê*. Template em `_Templates/relatorio.md`.

## Consequências

- O verificador desta instância ganha a checagem 15 (vem pela linhagem do
  ferramental, junto com o espelho na rede-mãe).
- A instância agro deve **adotar o padrão** (ela já tem a pasta; falta o frontmatter
  `autor:` e o check) — pendência registrada para a próxima janela dela.
- O SISTEMA desta instância não precisa de emenda: a pasta é derivada da estrutura e
  a lei vive nesta ADR (fonte única).

## Opções rejeitadas (e por quê)

- **Fora do substrato (1):** a doença que a agro corrigiu — o que sai do substrato
  perde verificação, história e dono; "o que não está na vault não aconteceu".
- **Autoria em prosa (2):** não é verificável por construção; a verdade mora no
  frontmatter, não no texto (lei herdada da linhagem).
- **Sub-pastas por agente (3):** localização como verdade — mover relatório mudaria
  autoria; contradiz o cânone herdado (frontmatter é a verdade, pasta não).

## Relacionado

[[DOUTRINA]] · [[Agentes/SISTEMA]] · [[Decisoes/INDEX]] — e, por referência textual
(sem wikilink entre vaults): ADR-0005 da instância agro; daily 2026-07-06 da rede-mãe.
