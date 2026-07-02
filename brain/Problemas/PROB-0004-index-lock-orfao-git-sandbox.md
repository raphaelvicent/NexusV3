---
tipo: problema
id: PROB-0004
titulo: "git de leitura do sandbox cria index.lock e o deixa orfao (bloqueia o git da Lei Zero)"
status: resolvido
severidade: media
descoberto_em: 2026-07-01
resolvido_em: 2026-07-01
tags: [problema, canal, git, sandbox]
---

# PROB-0004 — index.lock órfão por git de leitura do sandbox

## Sintoma

`git restore/add/commit` da Lei Zero falharam com `fatal: Unable to create
'.git/index.lock': File exists`, sem nenhum processo git em execução. Lock de **0 bytes**,
mtime 21:35 de 2026-07-01.

## Diagnóstico (arquivo:linha)

- O mtime do lock coincide com as execuções de `git status` feitas do sandbox nesta sessão
  (a manual do boot e a do `check_git` do verificador).
- `check_git` rodava `git status --porcelain` **sem** `--no-optional-locks`
  (`brain/_Scripts/verificar_integridade.py:183`, versão anterior a esta A(n)).
- `git status` faz *refresh* oportunista do index (escrita): cria `index.lock`; sobre o
  mount não-confiável ([[Problemas/PROB-0003-mount-trunca-arquivo]]) a operação não conclui
  de forma atômica e o lock fica órfão.

## Causa raiz

Comando git nominalmente "de leitura" com efeito colateral de **escrita** (refresh do
index), executado do **sandbox sobre o mount**. O canal não garante a conclusão; o lock
órfão bloqueia o git do ambiente autoritativo.

## Tentativas que falharam

- A suposição "git status é leitura inofensiva" — era ela o erro.

## Solução

- **Imediata:** Lei Zero removeu o lock manualmente (seguro: 0 bytes + nenhum processo git
  vivo).
- **Estrutural (por construção, nesta A(n)):** `check_git` passa a rodar
  `git --no-optional-locks status --porcelain`; regra anti-erro no [[Agentes/SISTEMA]] §6.

## Regra de prevenção

1. Todo git executado do sandbox é **leitura** e leva `--no-optional-locks`.
2. Operação de index (add/restore/renormalize/commit) **só no ambiente autoritativo**
   (SISTEMA §6).
3. Lock órfão: só remover após conferir **0 bytes + nenhum processo git**; na dúvida,
   perguntar antes de remover.

Relacionado: [[Problemas/PROB-0003-mount-trunca-arquivo]] (mesma família: canal/mount).
