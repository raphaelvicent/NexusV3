---
tipo: adr
id: ADR-0007
titulo: "Significado e mutabilidade do Nivel Contextual (NC)"
status: aceita
data: 2026-06-15
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, nc, agentes, contexto]
---

# ADR-0007 — Significado e mutabilidade do Nível Contextual (NC)

## Contexto
Uma instância externa propôs (em snapshots fora do tronco) reinterpretar o NC como
"profundidade de herança civilizacional acessível" e torná-lo **mutável** (promoção de
agentes entre níveis). A semente é boa e alinhada à tese, mas, como entregue, colidia com
o canônico sem reconciliar:

- [[Decisoes/ADR-0003-padrao-registro-agentes]] define `nc` como Nível Contextual 0–5 =
  **capacidade/autoridade**, e o verificador impõe invariantes que assumem `nc`/`geracao`
  estáveis (G≥4: `nc < criado_por.nc`; geração calculada na criação por `registrar_agente.py`).
- A escala proposta (NC1..NC5) não bate com a real (NC-0..NC-5; agentes vivem em 3/4/5).
- "Promoção" (subir o `nc`) quebraria o invariante "capacidade decresce".

Duas perguntas exigiam decisão consciente, não proclamação: (1) o que o NC significa;
(2) o NC é fixo ou muda ao longo da vida do agente.

## Opções consideradas
**Significado:** (1) redefinir NC como apenas "profundidade de herança"; (2) manter NC =
capacidade/autoridade (ADR-0003) e **adicionar** um papel derivado — o NC também indexa a
profundidade de contexto carregada (política de acesso); (3) criar um segundo eixo separado
("NH — Nível de Herança").

**Mutabilidade:** (A) NC fixo na vida do agente (o crescimento se dá pelo `estado:` do ciclo
de vida e por `inherited_context`, não pelo `nc`); (B) NC mutável (promoção), com critérios,
mecanismo e emenda aos invariantes do ADR-0003.

## Decisão
**Significado: opção 2.** O NC mantém o sentido canônico do ADR-0003 (capacidade/autoridade;
decresce na linhagem; um eixo, uma fonte = o campo `nc` do frontmatter). **Adiciona-se** uma
interpretação derivada: o NC também define a **profundidade da herança que um agente carrega
no contexto** (política de carga). Isso é uma *projeção* do `nc` existente — não um dado novo,
não uma redefinição. O mecanismo vive em [[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]].

**Mutabilidade: opção A (por ora).** Na V3 o NC é **fixo** para a vida do agente. A promoção
entre níveis fica **deferida e gated**: direção legítima, mas sem necessidade real hoje (só o
Auditor está ativo; um 2º agente é a FASE 6.1 do PLANO-0001) e quebraria invariantes
load-bearing. Se adotada no futuro, **exige** uma ADR que emende explicitamente o ADR-0003 e
defina critérios + mecanismo — decidida quando uma necessidade real (FASE 6.1+) a justificar.

## Consequências
- O ADR-0003 **não precisa ser emendado**: como escolhemos estender (não redefinir) e manter
  `nc` fixo, seus invariantes seguem intactos e o verificador não muda. (Emenda só seria
  necessária sob redefinição ou mutabilidade — nenhuma foi adotada.)
- A escala canônica permanece **NC-0..NC-5**, não NC1..NC5.
- A "profundidade por NC" é política de carga derivada (ADR-0008), não campo novo nem 2º registro.
- A promoção fica registrada como direção gated — não perdida, não construída.

## Opções rejeitadas (e por quê)
- **Redefinir NC como só "herança" (sig. 1):** descartaria a semântica de capacidade/autoridade
  de que a genealogia e os invariantes dependem → duas definições para o mesmo eixo = a doença
  "verdade em mais de um lugar" (BRIEFING).
- **Segundo eixo NH (sig. 3):** a profundidade de carga é derivável do `nc`; criar um eixo
  paralelo duplica e complica (contra "provar pequeno").
- **NC mutável agora (mut. B):** quebraria `nc < criado_por.nc` e a geração fixa, e exigiria
  máquina de avaliação/promoção (critérios, trajetória, mentoria) sem uso real — H2 puro,
  proibido construir antes da necessidade (ADR-0004; PLANO FASE 6).

## Relacionado
[[Decisoes/ADR-0003-padrao-registro-agentes]] · [[Decisoes/ADR-0008-memoria-em-camadas-projecoes-derivadas]] ·
[[Decisoes/ADR-0006-v3-brain-native-desacoplada-v2]] · [[DOUTRINA]]
