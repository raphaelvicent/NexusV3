---
tipo: adr
id: ADR-0002
titulo: "Manifesto e Teoria SMRNC como heranca civilizacional de toda instancia"
status: aceita
data: 2026-07-06
decisor: [Raphael (Lei Zero), Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, manifesto, teoria, genese, linhagem]
---

# ADR-0002 — Manifesto e Teoria como herança civilizacional

## Contexto

A Lei Zero identificou duas lacunas na herança entre instâncias: (1) o **motivo pelo
qual a rede existe** — construir o terreno onde inteligências vão morar localmente —
não estava registrado em lugar nenhum: a [[DOUTRINA]] cobre a identidade *desta*
instância, não o porquê da *linhagem*; (2) a **TEORIA_SMRNC**, cuja materialização é
o próprio DNA desta instância, vivia apenas no `doc/` da rede-mãe — no desacoplamento,
esta instância ficaria **cega à ciência que jurou materializar**.

## Opções consideradas

1. Escrever o motivo dentro da DOUTRINA de cada instância.
2. Referenciar a teoria na rede-mãe, sem copiar.
3. Um manifesto por instância, cada uma com o seu.
4. **MANIFESTO único da linhagem + cópia da teoria em cada instância, ambos semeados
   na gênese (escolhida).**

## Decisão

**Opção 4**, em cinco peças:

1. **[[MANIFESTO]]** (`brain/MANIFESTO.md`): declaração da Lei Zero sobre o porquê da
   linhagem, custodiada pela Trindade, presente na vault de **toda** instância. Um só
   texto, propagado — emendável apenas pela Lei Zero.
2. **`doc/TEORIA_SMRNC.md`**: cópia integral da teoria em cada instância (proveniência:
   `doc/` da rede-mãe, cópia byte-idêntica pela Lei Zero). Após o desacoplamento desta
   instância (V3.1), a cópia da linha viva torna-se a canônica da linhagem.
3. **Gênese emendada**: toda instância futura nasce com MANIFESTO + TEORIA semeados
   pelo Fundador no ato, junto com DNA e leis (emenda ao protocolo herdado — ADR-0009
   da rede-mãe, referência textual).
4. **Boot emendado**: a sequência de leitura do [[BRIEFING]] passa a começar pelo
   MANIFESTO — qualquer agente que entre na rede encontra o motivo antes da própria
   identidade.
5. **Herança por NC (política v2)**: agentes NC≥4 carregam o MANIFESTO no bundle de
   herança derivada (`registrar_agente.heranca_esperada`); NC-3 o encontra pelo boot.
   Bundles existentes são regenerados nesta A(n). A rede-mãe recebe cópia do MANIFESTO
   (coerência da política compartilhada de ferramental).

## Consequências

- Ferramental: política de herança atualizada no `registrar_agente.py` (vem pela
  linhagem, espelhada na mãe); os 4 bundles desta instância regenerados.
- A instância agro (descendente da rede-mãe) deve receber MANIFESTO + teoria + política
  na próxima janela dela — pendência de linhagem.
- O RUNBOOK/BOOT da rede-mãe (Bloco II) passam a implicar a semeadura de MANIFESTO +
  TEORIA em gêneses futuras; registro textual lá é pendência da mãe.

## Opções rejeitadas (e por quê)

- **Motivo dentro da DOUTRINA (1):** mistura escopo de instância com escopo de
  linhagem no mesmo arquivo — o DNA de cada semente muda (a agro provou), o motivo da
  linhagem não; fontes com cadências diferentes não coabitam.
- **Teoria por referência (2):** referência a outra vault morre no desacoplamento —
  a instância deve ser autossuficiente no que é constitutivo dela.
- **Manifesto por instância (3):** fragmentaria o motivo em versões divergentes — a
  doença "verdade em mais de um lugar" aplicada à alma da rede.

## Relacionado

[[MANIFESTO]] · [[DOUTRINA]] · [[BRIEFING]] ·
[[Decisoes/ADR-0001-relatorios-pasta-operacional-com-autoria]] — e, por referência
textual (vaults não se linkam): ADR-0009/0010 e TEORIA_SMRNC da rede-mãe.
