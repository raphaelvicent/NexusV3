---
tipo: sistema
tags: [sistema, regras]
---

# 🤖 SISTEMA — Regras operacionais do BRAIN-NEXUS V3

> Fonte canônica única das regras. Em divergência com qualquer outro arquivo, **este
> governa**. Boot em toda conversa: [[BRIEFING]] → [[STATUS]] → daily de hoje.

## 1. Tese e substrato

A vault é um programa cujo interpretador é um LLM. **Agente é contexto** (SMRNC): cada
agente é um arquivo em [Agentes/](.) com identidade, histórico e estado de ciclo de
vida no frontmatter. A vault = `C(n)`; a conversa = `A(n)`; o git = log de `A(n)`.

## 2. Regra de Nomes (imposta pelo verificador — [[Decisoes/ADR-0001-convencao-de-nomes]])

Nomes de arquivo e pasta: **sem acento, sem cedilha, sem espaço**; separador é hífen;
slugs minúsculos; IDs com 4 dígitos (ADR-0001, PROB-0001). Acento só no conteúdo e no
campo `titulo`. O verificador normaliza NFC antes de checar e rejeita (exit 1).

## 3. Unidade de organização ([[Decisoes/ADR-0002-unidade-de-organizacao]])

Esta é uma **memória de runtime**: a unidade é o **contexto/entidade** (o agente).
Pastas operacionais: `Agentes/` (blocos de contexto), `Decisoes/` (ADRs), `Problemas/`
(quarentena cognitiva), `Diario/` (log de A(n)). A lista de pastas operacionais é
**derivada da estrutura** pelo verificador — pasta nova entra na auditoria sozinha.

## 4. Ciclo de vida do agente (frontmatter é a verdade)

Estado no campo `estado:` — `ativo | latente | arquivado-vivo | arquivado-resumido |
arquivado-esquecido | banido` (SMRNC §11). A **localização do arquivo nunca** define
estado; só o frontmatter. A Trindade (Fundador/Auditor/Construtor) nunca arquiva.

## 5. 🔗 Cadeia de atualização (regra de escrita — vale também p/ meta-documentos)

> Nenhum arquivo é atualizado isolado. O evento só termina quando toda a cadeia foi
> percorrida, na ordem. Cada nota carrega no rodapé os destinos.

| Evento | Atualizar, nesta ordem |
|--------|------------------------|
| **Decisão de arquitetura** | 1. ADR em `Decisoes/` (com rejeitadas) → 2. Agentes/Componentes afetados → 3. Daily → 4. [[STATUS]] |
| **Problema/erro** | 1. `Problemas/PROB-NNNN` (causa-raiz + falhas) → 2. **regra anti-erro aqui no SISTEMA** + check no verificador → 3. Daily → 4. [[STATUS]] |
| **Mudança de estado de agente** | 1. frontmatter `estado:` do agente → 2. Daily → 3. [[STATUS]] |
| **Fechar o dia** | 1. Completar daily → 2. Notas tocadas → 3. [[STATUS]] → 4. `python _Scripts/verificar_integridade.py` (corrigir) → 5. commit |

## 6. Commit (lição operacional vira lei — FABLE A1)

O agente **prepara e confere**; o commit é executado pelo humano (Lei Zero) no
ambiente autoritativo. **Nunca commitar de mount/sandbox com visão divergente.**
Mensagem: `evento: <tipo> — AAAA-MM-DD: <resumo>`.

- Git do sandbox é **só leitura** e sempre com `--no-optional-locks` — sem isso, o
  refresh do index cria `index.lock` e pode deixá-lo órfão sobre o mount, bloqueando o
  git da Lei Zero ([[Problemas/PROB-0004-index-lock-orfao-git-sandbox]]). Operações de
  index (add/restore/renormalize/commit) só no ambiente autoritativo.
- Arquivo **recém-editado não se executa nem se valida a partir do mount** sem conferir
  completude contra a fonte-de-verdade — o mount pode servir o conteúdo novo clipado no
  tamanho antigo, produzindo **verde falso**
  ([[Problemas/PROB-0003-mount-trunca-arquivo]], regra 5). O verde que gateia o commit
  é o do **ambiente autoritativo**.

## 7. Esquecimento (requisito, não opcional)

Memória sem poda é acúmulo. `_Scripts/decair_contexto.py` varre o acervo e propõe
decaimento `Vivo→Resumido→Esquecido` (SMRNC §11). A Trindade e NC-3 nunca decaem.

## 8. Honestidade

"Demonstrado" ≠ "provado". Precedente vence regra: o exemplo na vault ensina mais que
a regra escrita — **mantenha os precedentes corretos**.
