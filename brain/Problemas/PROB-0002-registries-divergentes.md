---
tipo: problema
id: PROB-0002
titulo: "Dois registries divergentes na rede Nexus V2"
status: aberto
severidade: alta
descoberto_em: 2026-06-14
resolvido_em: null
tags: [problema, v2, infraestrutura]
---

# PROB-0002 — Dois registries divergentes na rede Nexus V2

## Sintoma
Um broadcast do AUDITOR (`receiver_id="all"`) foi entregue a 36 agentes, mas só ~6 são
reais; os demais são lixo de teste.

## Diagnóstico (arquivo:linha)
- `core/communication-kernel/data/registry.json` → 6 agentes limpos.
- Registry vivo do `.nexus` (usado por `CommunicationKernel(nexus_base_path=ROOT/".nexus")`)
  → **35** agentes; 30 são de teste (`test-agent-1`, `worker-1`, `non-existent-agent`...).
- Confirmado no audit log: `seq=78, routing_mode=broadcast, n_delivered=36, n_failed=0`.

## Causa raiz
O registry de runtime nunca é limpo das suítes de teste; e há duas fontes de registry
divergentes (a doença "verdade em mais de um lugar", na infraestrutura).

## Tentativas que falharam
- (nenhuma) — aberto para decisão.

## Solução
Pendente: (a) decidir qual registry é canônico; (b) limpar o registry de runtime.

## Regra de prevenção
Verificador da rede deve detectar agentes órfãos/fantasma; suítes de teste devem usar
registry isolado/efêmero. Relacionado: [[Problemas/PROB-0001-numero-do-cap]].
