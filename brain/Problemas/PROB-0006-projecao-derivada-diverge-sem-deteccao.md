---
tipo: problema
id: PROB-0006
titulo: "Projecao derivada pode divergir do frontmatter sem deteccao (tabela de agentes do STATUS)"
status: resolvido
severidade: alta
descoberto_em: 2026-07-02
resolvido_em: 2026-07-06
tags: [problema, projecao, verificador, seed, status]
---

# PROB-0006 — Projeção derivada diverge da fonte sem detecção

## Sintoma

**Primeira colisão real da PROVA 4.3** (seed-0001): as transições da prova mudaram o
frontmatter (Observador `latente→ativo`, Construtor `latente→ativo→latente`), mas a
tabela derivada no STATUS da semente permaneceu com os estados antigos — e o
verificador deu **VERDE** nas duas rodadas. "STATUS divergir da realidade é o pior
defeito possível" (cabeçalho do próprio STATUS) — e passou sem alarme.

## Diagnóstico

- `check_status_prosa` valida tokens **NC-x/Gy** contra o frontmatter — não valida a
  coluna **Estado** (nem Criado por/Linhagem) da tabela derivada.
- Nada obriga a regeneração da projeção após `core.ciclo_vida` transicionar: a tabela
  entre marcadores `TABELA-AGENTES:DERIVADA` é regenerável, mas a regeneração é passo
  manual da cadeia de fechar-o-dia — entre a transição e o fecho, a projeção mente.
- Vale para o ferramental **canônico e o espelho da semente** (cópia fina): a colisão
  apareceu na semente; a causa-raiz mora aqui.

## Causa raiz

Projeção derivada **sem check de coerência** é convenção — e garantia por convenção
apodrece (a régua de ouro da V2). A FASE 1 construiu o motor de regeneração; faltou o
anticorpo que torna a divergência **visível** (exit 1).

## Tentativas que falharam

- O verde das duas rodadas da prova: "verificador verde" não cobria esta classe.
  Demonstrado ≠ provado, mais uma vez.

## Solução (implementada em 2026-07-06)

`check_tabela_derivada()` no verificador canônico: regenera `tabela_status()` **em
memória** (importando o `core` irmão da vault verificada — funciona em qualquer
instância com o layout canônico) e compara com o bloco entre marcadores do STATUS;
divergência = **ERRO** com instrução de regenerar (`--status-table`); STATUS sem
marcadores = aviso. **Teste negativo provado no rig:** transicionar um agente sem
regenerar → VERMELHO (exit 1); regenerar → cura. Espelhado na `seed-0001` por cópia
de linhagem (Lei Zero); pendente de levar à instância agro na próxima janela dela.

## Regra de prevenção

1. Toda projeção derivada nasce com **check de coerência** no verificador — projeção
   sem check é duplicação disfarçada (ADR-0008 na prática).
2. Transição de estado → regenerar `--status-table` no fecho do evento (cadeia de
   atualização), até o check existir e enquanto a regeneração for manual.

Relacionado: [[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]] ·
[[Decisoes/ADR-0011-governanca-por-latencia-em-cascata]] · PROVA 4.3 (daily da semente,
2026-07-02 — referência textual; vaults não se linkam).
