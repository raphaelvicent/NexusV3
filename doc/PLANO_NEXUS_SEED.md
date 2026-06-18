---
tipo: plano
id: PLANO_NEXUS_SEED
titulo: "NEXUS SEED — construção incremental da V3.1 (instância-semente isolada)"
status: proposta
data: 2026-06-15
autoria: Auditor (NC-4/G2), a partir de consenso de arquitetura com a Lei Zero (Raphael)
base: tronco canônico V3 BRAIN-native (após o commit do INDEX) + evidência V0→V2
relacionado: [PLANO-0001, ADR-0003, ADR-0004, ADR-0005, ADR-0006, ADR-0007, ADR-0008, DOUTRINA]
tags: [plano, seed, v3.1, genese, heranca, governanca]
---

# PLANO_NEXUS_SEED — construção da V3.1 pela instância-semente

> **Propósito.** Esta é a linha a seguir. Ela preserva o contexto e as decisões da longa
> sessão que partiu de uma conversa externa e convergiu em engenharia. A V3.1 **não** é
> uma reescrita num repo paralelo — é alcançada **evoluindo o tronco atual** em tijolos
> enforçados e **fazendo nascer uma instância-semente isolada** que a rede ancestral
> constrói e observa. Cada passo: pequeno, verde no verificador, commit da Lei Zero, A(n)
> registrada. O commit é sempre da Lei Zero no ambiente autoritativo (SISTEMA §6).

---

## 1. Princípios que regem este plano (não violar)

1. **Provar pequeno.** Um tijolo por fase. Nada de H2 (serialização, locks, barramento,
   execução autônoma) antes de uma falha real (Fase 4) exigir. Construir antes = proibido
   (ADR-0004; PLANO-0001).
2. **Uma fonte de verdade; derive, não duplique.** O que pode ser derivado do frontmatter,
   derive (ADR-0002/0003/0008). Lista mantida à mão é a doença (PROB-0002).
3. **Governança por construção.** O substrato deve tornar o estado ruim *irrepresentável*
   e o verificador (exit 1) é autoridade. Lição da auditoria da V2: garantia por convenção
   apodrece; enforce no substrato.
4. **Demonstrado ≠ provado.** Nenhum número/alegação entra como fato sem processo
   verificável (SISTEMA §8). Nada de inflação nem de elogio no registro.
5. **Existência ≠ operação.** Existir é barato; operar (chamada LLM) é caro. Gateia-se a
   **operação** (ativação), não a existência (SMRNC §7).
6. **Verde antes de commit.** `python brain/_Scripts/verificar_integridade.py brain` em
   exit 0 ao fim de cada fase. O commit é da Lei Zero.

---

## 2. Decisões consolidadas desta sessão (o contexto a preservar)

1. **Manter o tronco** atual (não reconstruir repo paralelo). A V3.1 emerge por evolução +
   nascimento da semente.
2. **Instância-semente isolada**, nascida **dentro da pasta da V3** como pasta-irmã
   `seed-0001/` (próprio `brain/`+`core/`+verificador), **fora** do `brain/` canônico.
3. **Mesmo grafo, sem ligação:** abrindo a raiz da V3 no Obsidian, `brain/` e
   `seed-0001/brain/` aparecem como **dois clusters desconexos** (nenhum wikilink cruza).
4. **A ancestral constrói e observa** a semente **read-only** (via `--vault`), sem
   interferência. **Desacoplamento futuro:** mover `seed-0001/` para fora + `git init` —
   como a V3 saiu da V2. **Sem repo git aninhado.**
5. **Protocolo de gênese da Trindade:** Fundador (DNA/propósito da instância) → Auditor →
   Auditor cria a sub-rede de Auditoria (ex.: Observador) → [rede pronta] → Construtor →
   sub-rede de Construção. Sequência: **visão → consciência crítica → expansão**.
6. **Portão na ATIVAÇÃO (não na criação).** O Construtor é **criado de início porém
   latente**; o Auditor **autoriza sua ativação** quando a Auditoria julgar prontidão, e
   **pode desativá-lo** (com cascata na sub-rede de Construção). Isto evita, por ora, o
   código de criação ciente-da-Trindade.
7. **Eixo de autoridade assimétrico** (camada nova): o Fundador orquestra os dois; o
   **Auditor governa a ativação/desativação do Construtor**; o Construtor governa sua
   sub-rede mas **não** a de Auditoria. Controle num sentido só: auditoria → construção.
8. **NC** (ADR-0007): capacidade/autoridade (0–5) **e** profundidade de herança carregada;
   **fixo** por ora (promoção deferida/gated). Agente abaixo do Auditor = NC-3/G4;
   Construtor = NC-4/G3 (Trindade, isento da queda de NC).
9. **Memória em camadas** (ADR-0008): fonte única (frontmatter+Markdown); YAML/JSON só como
   **projeção derivada**; economia vem de **carregar por NC**, não do formato; cânone legível.
10. **Herança cognitiva** = derivada da linhagem + projetada por NC + enforçada; **não**
    copiada por agente (doença do `heranca_completa.md` da V2) nem carregada-tudo.

---

## 3. O que foi REJEITADO (e por quê) — o ativo mais valioso deste plano

- **Reconstruir um repo `V3.1` do zero com tudo embutido.** É o big-bang que a auditoria
  da V2 ensina a temer (arquitetura rica, enforcement fraco). Perde a linhagem git/A(n),
  reabre "qual é o canônico?", herda os mesmos gremlins de canal. → Evoluir o tronco.
- **Ressuscitar o kernel de mensagens da V2.** As Fases 1–3 provaram que o barramento era
  a metade **lenta e quebrada** (send ~125 msg/s, broadcast quebrado, Founder mudo), e o
  benchmark mostrou que throughput é irrelevante quando a cognição (LLM) domina. A metade
  valiosa (projeção de contexto por NC+parentesco) a V3 já tem via vault + ADR-0007/0008.
- **Portão de gênese na criação.** Exigiria criação ciente-da-Trindade já; contradiz
  "existência ≠ operação". → Portão na **ativação**.
- **Mitologia (EVENT-000X, "sessão mais importante da história", "metacognição
  civilizacional" como conceito novo).** Duplica o que a genealogia/ADRs já registram e
  infla o log. → Doutrina vai na DOUTRINA; decisão vai em ADR; o resto não entra.
- **Herança "completa" copiada por agente** (modelo V2). → Derivada e por profundidade.

---

## 4. Arquitetura da instância-semente

```
NexusV3_BRAIN-native/            ← repo ancestral (grandfathered; tooling canônico aqui)
├── brain/        core/   doc/   ← rede ancestral (a que observa)
└── seed-0001/                   ← instância-semente (isolada; sem wikilink à ancestral)
    ├── brain/                   ← C(n) da semente (própria genealogia)
    └── core/                    ← cópia fina do core (estado/ciclo_vida/acao)
```

- **Isolamento por caminho:** o verificador/`core.estado` canônicos miram `brain/` e nunca
  tocam `seed-0001/`. A semente roda seu próprio verificador (`--vault seed-0001/brain`).
- **Gênese da semente (mínima):** Fundador + Auditor semeados; o Auditor cria o **Observador**
  (NC-3/G4, linhagem de Auditoria); **Construtor semeado e latente**.
- **A prova:** a Auditoria (Observador) avalia prontidão → sob escalonamento humano o Auditor
  **ativa** o Construtor → depois **desativa** (cascata). A ancestral observa e registra.

---

## FASE 0 — Endurecer o chão (canal + verificador). Pré-requisito de tudo.

**0.1 — `.gitattributes` na raiz.** `* text=auto`, `*.md text eol=lf`, `*.py text eol=lf`.
*Aceite:* após `git add --renormalize .`, o churn de CRLF some do `git status`.

**0.2 — `check_encoding()` no verificador.** ERRO se um `.md` não for UTF-8 ou tiver BOM
16-bit. *Aceite:* gravar um `.md` em UTF-16 deixa o verificador VERMELHO (teste negativo).
*Por quê:* teria pego o bug do INDEX (PowerShell `>` gravou UTF-16).

**0.3 — FASE 3 do PLANO-0001 (pontos cegos).** `check_core()` (core/*.py não-vazios +
README/__init__), `check_status_prosa()` (NC/G citados no STATUS == frontmatter),
`check_trindade()` (Fundador/Auditor/Construtor com `trindade:true`, NC/G 5/1·4/2·4/3).
*Aceite:* cada checagem demonstrada pegando seu defeito-alvo (teste negativo por checagem).

> **Gate 0:** verificador verde no tronco **e** cada nova checagem provada com teste
> negativo. Commit (Lei Zero): `evento: endurecer — AAAA-MM-DD: canal + check_encoding/core/prosa/trindade`.

---

## FASE 1 — Motor de derivação (fonte única em ação).

**1.1 `[PLANO-0001 §1.1]` — Tabela de agentes derivada.** `tabela_status()` +
`python -m core.estado --status-table`; o STATUS passa a "tabela derivada — não editar à mão".
*Aceite:* tabela gerada == frontmatter; some a duplicação manual.

**1.2 — Generalizar para projeções (base do ADR-0008 e da herança).** O motor passa a
emitir projeções derivadas escopadas por NC (o `--adr-index` já é a primeira). *Aceite:*
projeção gerada do frontmatter, marcada "derivada — regenerar", regenerável; escreve em UTF-8.

> **Gate 1:** verde; projeções derivadas funcionando. Commit por evento.

---

## FASE 2 — ADRs de fundamento (decidir antes de codar o mecanismo).

> Números atribuídos **na aceitação**, sequenciais (regra de numeração — PLANO-0001 FASE 0).

**2.1 — ADR do protocolo de gênese da Trindade.** Portão na **ativação**; eixo de autoridade
assimétrico (Auditor governa ativação/desativação do Construtor); escopo = SEED/instância
nova (tronco migrado grandfathered, ADR-0005); layout da semente isolada. *Opções rejeitadas:*
portão-na-criação; rebuild de repo.

**2.2 — ADR da herança cognitiva.** Derivada da linhagem + projetada por NC + enforçada;
gerada na criação. Amarra ADR-0003 (`inherited_context`) + 0007 (profundidade) + 0008
(projeção). *Opção rejeitada:* herança-completa-copiada (V2).

**2.3 — ADR da governança por latência em cascata + auditoria vertical.** O Auditor desativa
o Construtor → cascata na sub-rede de Construção (Trindade isenta); auditoria vertical (pai
verifica subárvore) é o mesmo eixo. *Opção rejeitada:* sem portão (ativação livre).

> **Gate 2:** ADRs criadas (conformes ao template, com opções rejeitadas), índice de ADRs
> regenerado, verde. Commit por evento.

---

## FASE 3 — Mecanismos no core (construir o que as ADRs decidiram).

**3.1 — Herança derivada.** `registrar_agente.py` passa a gerar o *bundle de herança*
derivado por NC (não copia docs); `check_heranca()` no verificador (herança resolve e é
coerente com a linhagem). *Aceite:* agente novo nasce com herança derivada; adulterar →
VERMELHO.

**3.2 — Cascata/latência + autoridade de ativação.** `ciclo_vida` ganha (a) transição em
cascata (pai→latente leva a subárvore a latente; Trindade isenta) e (b) pré-condição de
ativação (agente de Construção só ativa por autorização do Auditor / prontidão da Auditoria);
`check_cascata()` no verificador (nenhum `ativo` sob ancestral `latente`, exceto Trindade).
*Aceite:* testes negativos pegam cada violação; o ritual humano atual segue inalterado.

> **Gate 3:** verde + cada mecanismo com teste negativo demonstrado. Commit por evento.
> **Não** habilitar execução autônoma.

---

## FASE 4 — A instância-semente (o experimento / a prova).

**4.1 — Layout isolado.** Criar `seed-0001/{brain,core}` como vault isolado, pasta-irmã da
V3, fora do `brain/` canônico, sem wikilink à ancestral. *Aceite:* `core.estado`/verificador
canônicos **não** veem a semente; a semente tem seu próprio verde.

**4.2 — Gênese mínima da semente.** Semear Fundador + Auditor; o Auditor cria o **Observador**
(NC-3/G4, Auditoria); **Construtor semeado e latente**. *Aceite:* `core.estado --vault
seed-0001/brain` lista a rede; Construtor latente; verde.

**4.3 — A prova (sob escalonamento humano).** O Observador avalia prontidão; o Auditor
**ativa** o Construtor; depois o Auditor **desativa** o Construtor (cascata). A ancestral
observa **read-only** e registra. *Aceite:* uma daily na semente documentando a **primeira
colisão** — é isso que escolhe o próximo tijolo (não antecipar H2).

> **Gate 4:** verde na semente; **zero** interferência no tronco (verificador canônico
> intacto). Commit por evento. Tijolos de H2 (serialização/gatilhos) só se 4.3 produzir
> uma falha real que os exija.

---

## FASE 5 — Decisões pendentes (Lei Zero, ortogonais).

**5.1 — PROB-0001 (número do cap).** Decidir a topologia e derivar o número por construção;
corrigir os docs. Cap fora de qualquer patente até resolver.

**5.2 — Desacoplar a semente → V3.1.** Quando provada, mover `seed-0001/` para fora +
`git init`. A semente vira a **V3.1** oficial; a ancestral permanece como instância de origem.

---

## 6. Ordem de execução e regra de ouro

Fase 0 → 1 → 2 → 3 → 4 → (5 quando couber). Um commit por fase, mensagem
`evento: <tipo> — AAAA-MM-DD: <resumo>`, sempre após verde, sempre pela Lei Zero.
**Regra dura:** não pular para os tijolos de H2 sem uma falha real da Fase 4 que os justifique.

## 7. Referências (linhagem e evidência)

Teoria: `doc/TEORIA_SMRNC.md`, `doc/NEXUS_V3_PRINCIPIOS_FUNDAMENTAIS.md`. Decisões:
`brain/Decisoes/` (ADR-0001..0008) + `brain/DOUTRINA.md`. Evidência V0→V2 (externa, não
versionada aqui): PARECER de linhagem; Fases 1–3 do kernel (probe vivo, carga); benchmark
Nexus×AutoGen; guia de herança cognitiva; auditoria de arquitetura da V2. Plano irmão:
`doc/PLANO-0001-reconciliacao-core-v3.md` (FASE 2 do PLANO-0001 é N/A neste tronco —
`execution.py` era da camada Grok, ausente).
