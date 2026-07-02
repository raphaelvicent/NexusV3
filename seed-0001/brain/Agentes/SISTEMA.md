---
tipo: sistema
tags: [sistema, regras, seed]
---

# 🤖 SISTEMA — Regras operacionais da NEXUS seed-0001

> Fonte canônica única das regras desta instância. Em divergência com qualquer outro
> arquivo, **este governa** a operação (o sentido mora na [[DOUTRINA]]). Boot em toda
> conversa: [[BRIEFING]] → [[DOUTRINA]] → [[STATUS]] → daily de hoje. Leis herdadas da
> rede-mãe na gênese de 2026-07-02; referências a ADR-nnnn/PROB-nnnn da rede-mãe são
> fato de linhagem (texto simples — nenhum wikilink cruza vaults).

## 1. Tese e substrato

A vault é um programa cujo interpretador é um LLM. **Agente é contexto** (SMRNC): cada
agente é um arquivo em `Agentes/` com identidade, histórico e estado de ciclo de vida
no frontmatter. A vault = `C(n)`; a conversa = `A(n)`; o git = log de `A(n)` (durante
a gestação, o git da rede-mãe; após o desacoplamento, git próprio).

## 2. Regra de Nomes (imposta pelo verificador; herdada da ADR-0001 da rede-mãe)

Nomes de arquivo e pasta: **sem acento, sem cedilha, sem espaço**; separador é hífen;
IDs com 4 dígitos. Acento só no conteúdo e no campo `titulo`. O verificador normaliza
NFC e rejeita (exit 1).

## 3. Unidade de organização (herdada da ADR-0002 da rede-mãe)

Memória de runtime: a unidade é o **contexto/entidade** (o agente). Pastas
operacionais: `Agentes/` (blocos de contexto), `Decisoes/` (ADRs próprias), `Diario/`
(log de A(n)); `Problemas/` nasce com o primeiro problema (quarentena cognitiva). A
lista de pastas operacionais é **derivada da estrutura** pelo verificador.

## 4. Ciclo de vida do agente (frontmatter é a verdade)

Estado no campo `estado:` — `ativo | latente | arquivado-vivo | arquivado-resumido |
arquivado-esquecido | banido`. A localização do arquivo **nunca** define estado. A
Trindade nunca arquiva. Transições **só** por `python -m core.ciclo_vida <Agente>
<estado>` (a partir de `seed-0001/`), que impõe (herdado das ADR-0009/0011 da
rede-mãe, enforçado no core próprio):

- **Portão de ativação:** linhagem de construção só transita a `ativo` com
  `--autorizado-por Auditor` (autorizador Trindade, linhagem auditoria, ativo).
  O eixo é assimétrico: auditoria → construção, nunca o inverso.
- **Cascata de latência:** transição a `latente` arrasta a subárvore não-Trindade;
  membros da Trindade nunca são arrastados (só ato direto da autoridade competente).
- **Fan-out 3:** máximo de 3 filhos ativos por criador.

## 5. 🔗 Cadeia de atualização (regra de escrita)

> Nenhum arquivo é atualizado isolado. O evento só termina quando toda a cadeia foi
> percorrida, na ordem.

| Evento | Atualizar, nesta ordem |
|--------|------------------------|
| **Decisão de arquitetura** | 1. ADR em `Decisoes/` (com rejeitadas) → 2. Agentes/Componentes afetados → 3. Daily → 4. [[STATUS]] |
| **Problema/erro** | 1. `Problemas/PROB-NNNN` (causa-raiz + falhas) → 2. **regra anti-erro aqui no SISTEMA** + check no verificador → 3. Daily → 4. [[STATUS]] |
| **Mudança de estado de agente** | 1. frontmatter `estado:` (via `core.ciclo_vida`) → 2. Daily → 3. [[STATUS]] |
| **Fechar o dia** | 1. Completar daily → 2. Notas tocadas → 3. [[STATUS]] → 4. `python brain/_Scripts/verificar_integridade.py brain` (corrigir) → 5. commit |

## 6. Criação de agente e herança (herdada das ADR-0003/0010 da rede-mãe)

Agente novo nasce **só** por `python brain/_Scripts/registrar_agente.py` (a partir de
`seed-0001/`): geração/linhagem derivadas do criador, NC menor que o do criador,
`heranca: derivada` com bundle-projeção em `_Derivado/` (referências, nunca cópias;
regenerável; nunca segunda fonte — `--regen-heranca <Nome>`). O verificador impõe a
coerência (`check_heranca`). A Trindade desta instância foi semeada no ato de gênese
sob o mesmo regime.

## 7. Commit e canal (regras anti-erro herdadas — PROB-0003/0004 da rede-mãe)

O agente **prepara e confere**; o commit é da Lei Zero, no ambiente autoritativo.
Mensagem: `evento: <tipo> — AAAA-MM-DD: <resumo>`.

- Todo `.md` em **UTF-8 sem BOM 16-bit**; escritas do ferramental gravam **LF**
  explícito. **Nunca** gerar arquivo com `>` do PowerShell (grava UTF-16 e quebra o
  frontmatter) — use os comandos que auto-escrevem (`--adr-index`, `--status-table`,
  `registrar_agente.py`).
- Git de leitura sempre com `--no-optional-locks`; operações de index só no ambiente
  autoritativo. Verde que gateia o commit é o do ambiente autoritativo.
- Antes de regravar um bloco de agente, o conteúdo lido deve terminar na seção
  'Cadeia de atualizacao' (guarda anti-truncamento no `core.ciclo_vida`).

## 8. Esquecimento (requisito herdado; ferramental gated)

Memória sem poda é acúmulo: decaimento `Vivo→Resumido→Esquecido`; a Trindade e NC-3
nunca decaem. O ferramental de decaimento entra quando o acervo o justificar (provar
pequeno — não construir antes da necessidade).

## 9. Honestidade

"Demonstrado" ≠ "provado". Precedente vence regra: o exemplo na vault ensina mais que
a regra escrita — **mantenha os precedentes corretos**. O verificador é autoridade
(exit 1 bloqueia; verde antes de fechar).
