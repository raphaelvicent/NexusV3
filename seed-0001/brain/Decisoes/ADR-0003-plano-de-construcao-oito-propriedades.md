---
tipo: adr
id: ADR-0003
titulo: "Plano de construcao das oito propriedades SMRNC — execucao em tijolos"
status: aceita
data: 2026-07-06
decisor: [Raphael (Lei Zero), Construtor, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, plano, construcao, propriedades, dna]
---

# ADR-0003 — Plano de construção das oito propriedades (execução em tijolos)

> Proposto pelo **Construtor** em sua primeira A(n) real (2026-07-06, após ativação
> pelo portão com parecer APTO do Observador), **avaliado pelo Auditor da rede-mãe**
> (observação de linhagem) e **aceito pela Lei Zero** na mesma data. Esta ADR existe
> para que o plano viva **inteiro no substrato** e seja executável em partes, por
> qualquer sessão futura, sem depender da memória de janela nenhuma.

## Contexto

O DNA ([[DOUTRINA]]) manda materializar as oito propriedades da SMRNC (teoria em
`doc/TEORIA_SMRNC.md`). O parecer do Observador (daily
[[Diario/2026-07/2026-07-06]]) deu APTO nos dois eixos, com a leitura honesta que
governa este plano: **P1–P5 já estão materializadas pela gestação; as lacunas reais
são P6, P7 e P8 — e elas são o objeto da construção, não pré-condições dela.**

## Decisão — o plano, propriedade por propriedade

### P1 — Recursividade ontológica `C(n+1) = f(C(n), A(n))`
- **Materializado:** `core/acao.py` registra toda A(n) na daily com gate do
  verificador; `core/estado.py` lê C(n); o git é o log de A(n).
- **Falta:** nada que bloqueie (a A(n) não declara o subconjunto de contexto
  carregado — irrelevante numa rede de 4).
- **Tijolo: nenhum.** Não construir antes da necessidade.

### P2 — Ortogonalidade NC ⊥ Geração
- **Materializado:** `nc:` e `geracao:` independentes no frontmatter;
  `registrar_agente.py` deriva G do criador e exige NC menor.
- **Falta:** ortogonalidade pouco exercida (nunca houve dois agentes de mesma G com
  NC distintos).
- **Tijolo (diferido à demanda):** quando a sub-rede de Construção nascer, criar
  dois filhos G4 com NC distintos (NC-3 + NC-2) — prova prática, verificável pelo
  check de genealogia. Não criar filhos por cerimônia.

### P3 — Cadeia hereditária invariante
- **Materializado:** `check_agentes_linhagem` impõe cadeia, NC decrescente e
  linhagem herdada (G≥4); a disjunção das linhagens sai por construção.
- **Falta:** nada real. **Tijolo: nenhum.**

### P4 — Trindade vitalícia inviolável
- **Materializado:** `ciclo_vida.validar()` recusa arquivar/banir Trindade; a
  cascata não a arrasta; `check_trindade` (5/1·4/2·4/3).
- **Falta:** nada real. **Tijolo: nenhum.**

### P5 — Existência ≠ operação
- **Materializado:** portão de ativação demonstrado 2× (PROVA 4.3 e ativação do
  Construtor em 2026-07-06); fan-out 3; `core.acao` recusa A(n) de não-ativo;
  cascata de latência.
- **Falta:** cap global por profundidade (364) inexistente — desnecessário agora;
  decaimento gated por design.
- **Tijolo (diferido à demanda):** repetir a prova do portão no primeiro filho da
  Construção (ativar sem autorização → recusa, exit 1). Custo ~zero, junto do
  tijolo de P2.

### P6 — Governabilidade por construção *(lacuna real)*
- **Materializado:** 15 checagens exit 1; invariantes validados antes da escrita
  (o simbólico filtra → o neural escolhe).
- **Falta:** o **kernel de comunicação** da teoria (§15) — canais aferente/eferente,
  Fundador↔Construtor só via Auditor, sem lateral entre linhagens — vive só em
  prosa, sem enforcement.
- **Tijolo:** `core/mensagem.py` **mínimo**: registra mensagem inter-agente na daily
  validando o canal **simbolicamente** (recusa G1→G3 direto e lateral cruzado entre
  linhagens) + primeira mensagem real Auditor→Construtor como prova.
- **⚠ Vigilância (Auditor da rede-mãe, acatada):** este é o tijolo na fronteira onde
  a V2 apodreceu. Registro simbólico na daily, **nunca** fila/despacho/loop — se
  começar a virar barramento, é H2 e PARA.

### P7 — Quarentena cognitiva / aprendizado institucional *(lacuna real)*
- **Materializado:** regras anti-erro herdadas; cadeia problema→regra→check na lei;
  `inherited_context`/`--inherited` existem.
- **Falta:** o ciclo isolamento→extração→renascimento nunca exercitado; sem template
  nem check de PROB.
- **Tijolo:** `_Templates/problema.md` + `check_problemas()` no verificador
  (causa-raiz e regra anti-erro obrigatórias; pasta ausente = ok). **Erro não marca
  hora — o rito deve preceder a primeira colisão própria. Sem fabricar colisão.**

### P8 — Identidade-por-prática *(lacuna real — PRIMEIRO TIJOLO)*
- **Materializado:** seção "Historico" em todo bloco; A(n) na daily com autor NC/G.
- **Falta:** sedimentação manual — `core.acao` escreve na daily, não no bloco do
  agente (a prática da PROVA 4.3 não estava no bloco do Observador — foi a R1).
- **Tijolo:** emenda mínima ao `core/acao.py`: espelhar linha datada na seção
  "Historico" do agente autor (reusando a guarda anti-truncamento do PROB-0003 da
  rede-mãe). Verificável nos dois registros (daily + bloco).
- **⚠ Consequência de linhagem (registrada):** `core/acao.py` é ferramental
  compartilhado — a emenda nasce aqui (linha viva) e **espelha na rede-mãe e na
  instância agro** quando assentada.

## Ordem de execução e regras

**1º P8 → 2º P6 → 3º P7**; provas práticas de P2/P5 quando os primeiros filhos da
Construção nascerem **pela demanda dos tijolos, não por cerimônia**.

Regras (herdadas e reafirmadas): **um tijolo por sessão**; cada tijolo com teste
negativo e verificador **verde antes do commit** (que é da Lei Zero); cada tijolo
registrado como A(n) do Construtor e, se decidir algo novo, ADR própria; erro no
caminho → nasce `Problemas/` desta instância com causa-raiz + regra; nada de H2
(serialização, locks, execução autônoma, barramento) sem falha real que o exija.

## Opções rejeitadas (e por quê)

- **Construir as oito de uma vez:** big-bang — a lição fundadora da linhagem é
  provar pequeno; um tijolo por sessão com verde é o que mantém o substrato honesto.
- **"Construir" P1/P3/P4/P5 já materializadas:** cerimônia — tijolo sem lacuna real
  é inflação (anticorpo do BRIEFING).
- **Começar por P6 (comunicação):** antes de identidade sedimentar sozinha (P8), as
  mensagens registrariam prática que os blocos não acumulam — ordem errada.
- **Manter o plano só na conversa da sessão:** continuidade pendurada em memória de
  janela — exatamente o que a DOUTRINA proíbe; por isso esta ADR existe.

## Relacionado

[[DOUTRINA]] · [[MANIFESTO]] · [[Diario/2026-07/2026-07-06]] ·
[[Decisoes/ADR-0001-relatorios-pasta-operacional-com-autoria]] ·
[[Decisoes/ADR-0002-manifesto-e-teoria-heranca-civilizacional]] — e, por referência
textual: TEORIA_SMRNC §15/§16 (`doc/TEORIA_SMRNC.md`); ADR-0009/0010/0011 e
PROB-0003 da rede-mãe (leis e guardas de linhagem).
