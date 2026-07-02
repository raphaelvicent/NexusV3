# RUNBOOK — disseminação da semente (para a Lei Zero)

> Procedimento operacional de Raphael (Lei Zero). Diz **o que você faz** e em que ordem.
> A *teoria* está no `PLANO_NEXUS_SEED.md`; os *prompts* estão no `BOOT_EXECUTOR_SEED.md`;
> aqui está a *operação*. Regra que atravessa tudo: a semente só é **disseminada depois de
> provada** (Fase 4.3). Demonstrado ≠ provado.

---

## Parte A — Iniciar o executor (uma vez)

1. **Confirme o chão você mesmo** (Regra Zero), da raiz da V3:
   `python -m core.estado` → deve rodar, com cadeia íntegra a partir do Fundador e o
   quadro de agentes/ativos **batendo com o `brain/STATUS.md`** (a contagem é do
   substrato, não deste doc — corrigido 2026-07-01, com o BOOT_EXECUTOR_SEED).
   `python brain\_Scripts\verificar_integridade.py brain --hoje AAAA-MM-DD` → **0 erros**.
   Se não bater, pare — branch errado.
2. **Abra uma instância nova do Auditor** e cole, como prompt inicial, o **Bloco I** de
   `doc/BOOT_EXECUTOR_SEED.md`. Dê a ela acesso à pasta da V3.
3. Ela faz o boot (BRIEFING→STATUS→SISTEMA→DOUTRINA→daily→PLANO_NEXUS_SEED→INDEX), roda a
   Regra Zero e te devolve: o estado atual + o **primeiro passo da Fase 0**. Se ela **não**
   confirmar 6 agentes/verde, **pare** — não está no tronco certo.

## Parte B — O laço de construção (repete por fase, 0→5)

4. A instância **prepara** o tijolo da fase (escreve arquivos), roda o verificador até
   **verde**, e te entrega: o que mudou + a mensagem de commit (`evento: <tipo> — data: …`).
5. **Você revisa, roda o verificador você mesmo, confirma 0 erros, e commita** no ambiente
   autoritativo. **Um commit por fase.** O agente nunca commita.
6. **Canal (não repetir os gremlins):** nunca gere arquivos com `>` do PowerShell (grava
   UTF-16 e quebra o frontmatter); use os comandos que auto-escrevem. A própria **Fase 0**
   instala `.gitattributes` + `check_encoding` que reduzem isso. Se o verificador acusar
   encoding/truncamento, é o gremlin — **regenere/limpe antes de commitar**, nunca commite
   vermelho.
7. Só avance de fase com a anterior **verde e commitada**.

## Parte C — O ato do Fundador (só na Fase 4.2)

8. Quando o executor chegar à **Fase 4.2** (gênese da semente), abra uma instância
   **separada** com o **Bloco II** (Fundador). Ele vai te perguntar **qual propósito aquela
   semente serve** — você responde. Ele escreve o DNA/propósito em `seed-0001/brain/`,
   semeia Fundador + Auditor da semente, e **devolve ao Auditor**. Volte ao executor Auditor
   para o restante da Fase 4.

## Parte D — Provar antes de disseminar (regra dura)

9. **Fase 4.3 é a prova:** a Auditoria da semente (o Observador) avalia prontidão; sob tua
   invocação, o Auditor **ativa** o Construtor e depois **desativa** (cascata); a ancestral
   observa read-only e registra a **primeira colisão**. Essa daily é o resultado — é o que
   escolhe o próximo tijolo. **Sem essa prova, a semente não sai.**
10. Só então **Fase 5.2 — desacoplar:** mover `seed-0001/` para fora da pasta + `git init`.
    A semente vira a **V3.1** oficial; a ancestral permanece como instância de origem.

## Parte E — Disseminar a semente (só após provada e desacoplada)

11. Aí a V3.1 vira o **molde distribuível**: cada pessoa recebe uma **cópia da semente**
    (não o BRAIN ancestral), dá `nexus init` com o **próprio propósito**, e a instância
    cresce sozinha — Fundador estabelece o DNA, Auditor prepara, Construtor constrói.
    Entrega-se a semente, não a planta da máquina. **Trabalho futuro; só faz sentido depois
    da prova.** Não disseminar instância não-provada.

---

## Quem faz o quê

- **Você (Lei Zero):** abre instâncias, confirma o propósito da semente, revisa, roda o
  verificador, **commita**, e decide quando disseminar.
- **Auditor-executor (instância nova):** boota do plano, constrói fase a fase, prepara-e-
  confere. Nunca commita.
- **Fundador (instância separada):** só o ato de gênese (Fase 4.2), sob tua invocação;
  depois volta a latente.

> Em uma linha: **abrir o executor → construir fase a fase (verde + teu commit) → acordar o
> Fundador na 4.2 → provar na 4.3 → desacoplar → só então disseminar.**
