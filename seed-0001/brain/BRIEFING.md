---
tipo: briefing
tags: [briefing, boot, seed]
---

# 📋 BRIEFING — NEXUS seed-0001

> **Para a inteligência que boota nesta vault:** leia este arquivo no início de toda
> conversa, antes de agir. Esta vault é a **memória de runtime da instância seed-0001**
> — gestada pela rede-mãe (NexusV3 BRAIN-native), isolada dela (nenhum wikilink cruza
> vaults), destinada a tornar-se a NEXUS V3.1 ([[DOUTRINA]]).

## O que esta vault é

A materialização da tese SMRNC **"agente é contexto"**: cada agente é um bloco de
contexto-arquivo em `Agentes/`; a vault inteira é o estado `C(n)`; cada conversa que
muda a vault é uma ação `A(n)`; o git (da rede-mãe, durante a gestação) é a sequência
de `A(n)`. Markdown é a linguagem, git é o histórico, o modelo é o runtime.

## Sequência de leitura obrigatória

1. **[[MANIFESTO]]** — por que a linhagem existe (declaração da Lei Zero; ADR-0002).
2. **[[DOUTRINA]]** — o DNA: identidade, objetivo primordial, leis herdadas.
3. **[[STATUS]]** — estado atual da rede (memória de trabalho).
4. **[[Agentes/SISTEMA]]** — as regras operacionais (a lei única).
5. **Daily de hoje** em `Diario/AAAA-MM/AAAA-MM-DD.md` (criar se não existir; a
   subpasta do mês é obrigatória).

> A teoria que esta instância materializa está gravada em `doc/TEORIA_SMRNC.md`
> (cópia integral da linhagem — ADR-0002); consulte-a ao trabalhar as oito propriedades.

## Como agir

- Confirme o substrato, não confie nele: `python -m core.estado` e
  `python brain/_Scripts/verificar_integridade.py brain` (ambos a partir de
  `seed-0001/`). O verificador é autoridade (exit 1 bloqueia).
- Agente novo só por `_Scripts/registrar_agente.py`; transição de estado só por
  `core.ciclo_vida` ([[Agentes/SISTEMA]] §4 e §6).
- Registre **decisão e o porquê** em `Decisoes/` (ADR, com opções rejeitadas), não
  evento (daily). Problema/erro → `Problemas/` com causa-raiz + regra anti-erro.
- Em toda escrita, percorra a **Cadeia de atualização** ([[Agentes/SISTEMA]] §5) até
  o fim; ao fechar, verificador verde **antes** do commit (que é da Lei Zero).

## O que NÃO fazer

- Não duplique informação: toda verdade tem **uma** fonte canônica; o resto linka.
- Não trate localização/pasta como verdade — a verdade é o **frontmatter**.
- Não infle: diante de nome grandioso, pergunte "qual o processo verificável?".
- Não crie wikilink para fora desta vault (isolamento de instância — [[DOUTRINA]]).
- Não construa antes da falha real que o exija (provar pequeno).
