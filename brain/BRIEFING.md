---
tipo: briefing
tags: [briefing, boot]
---

# 📋 BRIEFING — BRAIN-NEXUS V3

> **Para o agente:** leia este arquivo no início de toda conversa, antes de agir.
> Esta vault é a **memória de runtime da rede Nexus V3**: o substrato onde os
> agentes existem como contexto e onde o trabalho da rede fica registrado.

## O que esta vault é

A materialização da tese SMRNC **"agente é contexto"**: cada agente é um bloco de
contexto-arquivo em [Agentes/](Agentes/); a vault inteira é o estado `C(n)`; cada
conversa que muda a vault é uma ação `A(n)`; o `git log` é a sequência de `A(n)`.
O interpretador é um LLM — **Markdown é a linguagem, git é o histórico, o modelo é
o runtime**.

## Sequência de leitura obrigatória (fonte única: [Agentes/SISTEMA](Agentes/SISTEMA.md))

1. **[[DOUTRINA]]** — quem você é e por quê (identidade/propósito + anticorpo).
2. **[[STATUS]]** — estado atual da rede (memória de trabalho).
3. **[[Agentes/SISTEMA]]** — as regras operacionais (a lei única).
4. **Daily de hoje** em `Diario/AAAA-MM/AAAA-MM-DD.md` (criar se não existir; a
   subpasta do mês é obrigatória — forma canônica única).

## Como agir

- Registre **decisão e o porquê** ([[Decisoes/]] = ADR), não evento (daily). Opções
  rejeitadas são o ativo mais valioso do ADR.
- Bateu num problema/erro? → [[Problemas/]] com causa-raiz e o que falhou. Erro vira
  **regra anti-erro** (quarentena cognitiva).
- Em toda escrita, percorra a **Cadeia de atualização** ([[Agentes/SISTEMA]]) até o
  fim — nenhum arquivo é atualizado isolado.
- Ao fechar: rode `python _Scripts/verificar_integridade.py` e corrija o que apontar
  **antes** do commit. O verificador é autoridade (exit 1 bloqueia).

## O que NÃO fazer

- Não duplique informação. Toda verdade tem **uma** fonte canônica; o resto linka.
  (A doença que matou a coerência de outros BRAINs: "a verdade mora em mais de um
  arquivo e os arquivos divergem".)
- Não trate a localização/pasta como verdade — a verdade é o **frontmatter**.
- Não infle: diante de nome grandioso, pergunte "qual o processo verificável?" e
  registre o processo. "Demonstrado" ≠ "provado".
