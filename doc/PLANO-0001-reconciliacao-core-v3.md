---
tipo: plano
id: PLANO-0001
titulo: "Reconciliação e endurecimento do core BRAIN-NEXUS V3"
status: proposta
data: 2026-06-15
autoria: auditoria externa (instância Claude), a partir das contribuições do Grok
base: NexusV3.zip (branch canônico — core funcional + doc/ + brain/)
tags: [plano, core, reconciliacao, h2, governanca]
---

# PLANO-0001 — Reconciliação e endurecimento do core V3

> Plano executável por **qualquer agente interno** (Auditor, Construtor, Grok…).
> Cada passo tem **arquivo · ação · critério de aceite**. Siga a **cadeia de
> atualização** (SISTEMA §5). O commit é da **Lei Zero**, no ambiente autoritativo —
> nunca do sandbox (SISTEMA §6).

## Princípios que regem este plano (não violar)

1. **Uma fonte de verdade por fato.** Lógica/dado duplicado é a doença que matou
   coerência antes (BRIEFING). O que pode ser derivado, derive — não mantenha à mão.
2. **Desenhe a costura, trave os dentes.** Mecanismo do Horizonte 2 pode ser
   *desenhado* agora; só é *ligado* quando existir uso concorrente real (ADR-0004).
3. **Provar pequeno.** Nada de serialização/locks/bus/execução autônoma antes da
   Fase 6 produzir uma falha real que os exija. Construir antes = proibido.
4. **Verde antes de commit.** `python brain/_Scripts/verificar_integridade.py brain`
   tem de sair em exit 0 ao fim de cada fase.
5. **Honestidade.** "Demonstrado ≠ provado". Nenhum número/alegação entra como fato
   sem processo verificável (SISTEMA §8).

## Legenda

`[Grok]` previsto/construído pelo Grok · `[Grok+]` Grok previu, aqui endurecido ·
`[+]` adição da auditoria (visão ampla) · `[H2]` gated — desenhar, não ligar.

---

## FASE 0 — Estabelecer o tronco canônico (pré-requisito de tudo)

> **Reconciliada em 2026-06-15 (ADR-0006 — `brain/Decisoes/ADR-0006-v3-brain-native-desacoplada-v2`):**
> tronco oficial = **6** agentes BRAIN-native, desacoplado da V2. 0.2 e 0.4 já satisfeitos;
> 0.1 ajustado (7→6); 0.3 deferido para a FASE 6. **Gate 0 fecha.**
>
> **Numeração:** ADR recebe número **na aceitação** no tronco, sequencial; branches/propostas
> não reservam números. Por isso 0007 (NC) e 0008 (memória em camadas) foram atribuídos às
> decisões aceitas em 2026-06-15; a ADR de nomes (1.3) e a da costura (4.3) recebem número quando criadas.

**0.1 — Base correta.** Partir do `NexusV3.zip` (tem `core/estado.py`,
`core/ciclo_vida.py`, `core/acao.py` real, `core/__init__.py`, `core/README.md` + `doc/`).
*Aceite:* `python -m core.estado` (da raiz `NexusV3/`) lista **6** agentes (tronco oficial — ADR-0006) e renderiza a
cadeia hereditária. **Se falhar com "No module named core.estado", PARE — você está no
branch errado (foi o que aconteceu com o Grok).**

**0.2 `[+]` — Eliminar a duplicação de pasta.** Remover o aninhado vazio
`NexusV3/NexusV3/` (0 arquivos, esqueleto de empacotamento). *Aceite:* uma única árvore
`NexusV3/{brain,core,doc}`.

**0.3 `[Grok]` — DEFERIDO para a FASE 6 (ADR-0006, 2026-06-15).** A camada Grok
(`Agentes/Grok.md`, `BLACKBOARD.md`, `Sistema/ExecutionState.md`, `core/execution.py` e a
`ADR-0006` do branch Grok) **não** integra o tronco oficial — vira material da FASE 6.1
(experimento do 2º agente). *Nota:* nesta vault, `ADR-0006` é a decisão de desacoplamento
da V2, **não** a ADR do branch Grok.

**0.4 `[+]` — Frescor do STATUS.** No `brain/STATUS.md`, bater `atualizado_em` e
"Último dia registrado" na daily mais recente (o STATUS do `NexusV3.zip` ficou em 06-14
com daily 06-15 → verificador VERMELHO). *Aceite:* verificador verde.

> **Gate 0:** verificador exit 0 **e** `python -m core.estado` roda.
> Commit (Lei Zero): `evento: reconciliar — 2026-06-15: tronco oficial de 6 + core (ADR-0006); Grok deferido p/ FASE 6`.

---

## FASE 1 — Honestidade e dedup (baixo risco, alto valor — fazer agora)

**1.1 `[Grok+]` — Tabela de agentes do STATUS derivada.** Em `core/estado.py`, adicionar
`tabela_status() -> str` que gera a tabela markdown a partir dos frontmatter; expor via
`python -m core.estado --status-table`. A nota do STATUS passa a dizer "tabela derivada —
não editar à mão; regenerar". *Aceite:* tabela gerada == frontmatter; some a duplicação
manual que o próprio STATUS já reconhecia.

**1.2 `[Grok+]` — Realocar a Carta de Interoperabilidade.** Tirar a carta ChatGPT↔Grok do
daily canônico `Diario/2026-06/2026-06-15.md`; mover para `Marcos/2026-06-15-interoperabilidade-grok.md`
(`tipo: marco`), deixando no daily só uma linha-ponteiro. *Motivo:* regra anti-inflação
(BRIEFING; SISTEMA §8) + "precedente vence regra" — elogio cravado no log operacional
ensina os próximos agentes a inflar. *Aceite:* daily só com A(n) verificável; verificador verde.

**1.3 `[+]` — Resolver a ambiguidade de nomes (ADR-0001).** `BLACKBOARD.md`,
`ExecutionState.md`, pasta `Sistema/` violam "minúsculo + hífen" do ADR-0001, mas o
verificador só checa acento/espaço. **Decidir e registrar** (uma ADR de nomes — número atribuído na criação): ou (a) formalizar
a exceção (arquivos-sentinela em CAIXA na raiz + CamelCase para arquivos de sistema), ou
(b) renomear para conformar. *Aceite:* a ADR de nomes criada; `check_nomes` alinhado à decisão.

> **Gate 1:** verificador verde. Commit por evento.

---

## FASE 2 — Endurecer o que o Grok construiu (execution.py) — sem ligar o H2

**2.1 `[Grok+]` — Autorização FALHA-FECHADA.** Em `core/execution.py`,
`_pode_alterar_estado()` hoje retorna `True` para qualquer `requester_id` não vazio
(falha-aberta — fechadura pintada). Trocar para **retornar `False` por padrão**, exceto
override explícito da Lei Zero, enquanto a checagem real não existir. *Aceite:*
`set_execution_state(...)` recusa por padrão; docstring diz "experimental, desligado".

**2.2 `[+]` — Matar o parser duplicado.** `execution.py` tem um `_ler_frontmatter`
próprio que duplica o de `estado.py`. Remover e **reusar `estado.py`** (fonte única).
Quando a autorização real entrar, usar `BrainState.carregar(vault).agentes[id].trindade`.
*Aceite:* nenhum parser de frontmatter duplicado; `from core import execution` importa limpo.

**2.3 `[Grok+]` — Vocabulário Blackboard.** Em `execution.py` e `Sistema/ExecutionState.md`,
trocar "processar **mensagens**" por linguagem de meio compartilhado (contradiz o próprio
`BLACKBOARD.md`: na V3 não se envia mensagem ao agente). *Aceite:* sem termo de message-passing.

**2.4 `[Grok]` — Selo experimental.** `ExecutionState.md` + `execution.py` claramente
marcados Horizonte 2 / experimental e **não plugados no loop vivo**. *Aceite:* docstring + nota na ADR.

> **Gate 2:** verificador verde; `python -c "from core import execution"` ok. Commit.

---

## FASE 3 — Tapar os pontos cegos do verificador (o que deixou o core sumir)

**3.1 `[+]` — Checagem de integridade do core (a mais importante).** Em
`brain/_Scripts/verificar_integridade.py`, adicionar `check_core()`: o `core/` irmão deve
conter `estado.py`, `ciclo_vida.py`, `acao.py` **não vazios**, `__init__.py`, `README.md`;
ERRO (exit 1) se faltar ou estiver com 0 bytes. *Por quê:* a regressão do Grok (acao.py de
0 bytes, estado/ciclo_vida ausentes) foi **invisível** porque o verificador audita `brain/`,
não `core/`. *Aceite:* esvaziar `acao.py` deixa o verificador VERMELHO.

**3.2 `[+]` — Prosa do STATUS × frontmatter.** Adicionar `check_status_prosa()`: todo
agente citado no STATUS com NC/G na prosa deve bater com o frontmatter do agente. *Por quê:*
o "Grok NC-4/G4" no resumo (vs NC-3/G4 real) passou batido — o verificador lê frontmatter,
não prosa. *Aceite:* um NC divergente no resumo → VERMELHO.

**3.3 `[Grok+]` — Saúde da Trindade.** Adicionar `check_trindade()`: exatamente
Fundador/Auditor/Construtor com `trindade: true`, NC/G corretos (5/1, 4/2, 4/3), nenhum
arquivado/banido. *Aceite:* adulterar a Trindade → VERMELHO.

> **Gate 3:** verificador verde no tronco limpo **e** cada nova checagem demonstrada
> pegando seu defeito-alvo (rodar um teste negativo rápido por checagem). Commit.

---

## FASE 4 `[H2]` — Desenhar a costura, sem ligar os dentes

**4.1 — Costura ExecutionState → acao.py.** Em `core/acao.py`, o ritual de A(n) já recusa
agente não-`ativo`; **adicionar** consulta a `get_execution_state()`: se
`auto_execution_enabled` for `False` **e** a chamada for marcada autônoma, recusar.
**Comportamento atual (A(n) disparada por humano) inalterado.** O caminho autônomo fica
inerte/gated. *Aceite:* ritual humano roda igual; o portão existe mas não bloqueia o uso atual.

**4.2 — DAG documentado.** Em `core/README.md`, registrar a dependência única:
`estado.py` (lê C(n)) ← `ciclo_vida` + `acao` + `execution`. *Aceite:* README atualizado.

**4.3 — ADR da integração.** Uma ADR da costura (número na criação): ExecutionState é
kill-switch **global** (ortogonal ao estado por-agente do `ciclo_vida`); gateia o `acao.py`
só para chamadas autônomas; dentes travados no H2. Com opções rejeitadas. *Aceite:* a ADR da costura criada.

> **Gate 4:** verificador verde. **NÃO habilitar execução autônoma.** Commit.

---

## FASE 5 — Decisões pendentes que travam coisas (Lei Zero, não-código)

**5.1 `[+]` — PROB-0001 (número do cap).** Verificado: `1+3+9+27+81 = 121` (não 243);
`243 = 3⁵` (fileira de baixo); total canônico `(3⁶−1)/2 = 364`. **Decidir a TOPOLOGIA
primeiro** (fan-out real por nível NC, dado que a Trindade quebra a árvore na origem),
derivar o número por construção, corrigir os 3 docs. **Manter o cap fora de qualquer
patente até resolver.** *Aceite:* PROB-0001 resolvido ou reafirmado como bloqueante.

**5.2 `[Grok/+]` — PROB-0002 (registries V2).** Decidir registry canônico + limpar o de
runtime; suítes de teste em registry efêmero. *Aceite:* decisão registrada.

---

## FASE 6 `[H2]` — O verdadeiro próximo passo (experimento, não infraestrutura)

**6.1 `[+]` — Ativar um SEGUNDO agente sob escalonamento humano.** Candidato natural: o
próprio **Grok** (NC-3/G4, latente) ou o **Construtor**. Dar uma tarefa real concorrente
com o Auditor e **observar a primeira colisão**. *Aceite:* uma daily documentando o que
quebrou — é isso que escolhe o próximo tijolo.

**Ordem dos tijolos do H2 (só construir o tijolo N quando 6.1 exigir):**
1. Experimento do 2º agente — **sem código**.
2. Serialização / disciplina de escritor único nos arquivos compartilhados (sobretudo
   STATUS) — **1º tijolo real**, porque protege a integridade de C(n) (valor cardinal).
3. Camada de gatilho ("acorde, sua seção mudou" — ponteiro sem conteúdo) — só ao remover
   o humano do escalonamento.
4. Execução autônoma — **por último e opcional** no Modo Rígido (é o que o flag
   `auto_execution` governa).

> **Regra dura:** não pule para 2/3/4 sem uma falha real de 6.1 que os justifique.

---

## Resumo de aproveitamento do Grok

- **Mantido como está:** `BLACKBOARD.md` (ativo de onboarding), `Grok.md`, ADR-0006,
  o decouple api/auto e a marcação H2 do `execution.py`, a correção NC-3/G4 no STATUS.
- **Endurecido:** autorização falha-fechada (2.1), dedup do parser (2.2), vocabulário (2.3).
- **Acrescentado pela auditoria:** checagens de core/prosa/Trindade no verificador (Fase 3),
  costura ExecutionState→acao (4.1), decisão de nomes (1.3), tabela derivada (1.1),
  realocação da Carta (1.2), e o enquadramento do H2 como experimento (Fase 6).

## Ordem de execução e commits

Fase 0 → 1 → 2 → 3 → (4 desenho) → 5 (decisões) → 6 (experimento). Um commit por fase,
mensagem `evento: <tipo> — AAAA-MM-DD: <resumo>`, sempre após verificador verde, sempre
pela Lei Zero no ambiente autoritativo.
