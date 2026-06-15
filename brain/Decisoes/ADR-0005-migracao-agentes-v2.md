---
tipo: adr
id: ADR-0005
titulo: "Migração dos agentes da rede V2 para blocos de contexto no BRAIN"
status: aceita
data: 2026-06-14
decisor: [Raphael, Auditor]
substitui: null
substituida_por: null
tags: [adr, decisao, migracao, agentes]
---

# ADR-0005 — Migração dos agentes V2 → blocos de contexto V3

## Contexto
A rede V2 tem 6 agentes reais no registry: founder-agent, auditor-agent, techlead-agent
(nível 3) e backend-agent, frontend-agent, devops-agent (nível 1). Para o core V3 operar
sobre a rede real, esses agentes precisam existir como blocos de contexto no BRAIN
(registry = `Agentes/`, ADR-0004). **A migração não é mecânica:** a V2 não registrava
linhagem (todos `parent=None`) e usava NC=Nível de Consciência (0–3), incompatível com
NC=Nível Contextual (0–5) da V3.

## Decisão
Mapeamento aplicado (a Trindade já existe; criam-se Backend/Frontend/DevOps via
`registrar_agente.py`):

| Agente V2 (nível) | Bloco V3 | NC/G | Criado por | Linhagem |
|-------------------|----------|------|-----------|----------|
| founder-agent (3) | Fundador | NC-5/G1 | — | fundacao |
| auditor-agent (3) | Auditor | NC-4/G2 | Fundador | auditoria |
| techlead-agent (3) | Construtor | NC-4/G3 | Auditor | construcao |
| backend-agent (1) | Backend | NC-3/G4 | Construtor | construcao |
| frontend-agent (1) | Frontend | NC-3/G4 | Construtor | construcao |
| devops-agent (1) | DevOps | NC-3/G4 | Construtor | construcao |

Estado inicial de todos (exceto Auditor) = `latente`: o "online" da V2 (heartbeat) é
existência canônica registrada, não operação ativa (distinção P5). Só o Auditor está
`ativo` (operando esta sessão).

## Interpretações (marcadas — revisáveis por Lei Zero)
1. **techlead-agent → Construtor.** Interpretação: o TechLead coordena a execução
   (despacha ao backend) = Guardião da Solução. Nominalmente "techlead" ≠ "construtor";
   se a visão reservar o Construtor para outro papel, esta linha muda.
2. **backend/frontend/devops (nível 1 V2) → NC-3/G4.** Re-nivelamento: na V2 eram
   "executores nível 1", mas funcionalmente são **donos de domínio** (backend inteiro,
   etc.), o que é NC-3 (coordenação de domínio) na escala V3 — domínios típicos da
   sub-rede de Construção (Princípios §7.3). Não são NC-1.
3. **Genealogia imposta, não preservada.** A V2 não tinha linhagem; `criado_por` aqui é
   atribuído pela ontologia V3 (Construtor cria os domínios de Construção), não migrado.

## Consequências
- A rede real passa a existir como C(n) no BRAIN; o core V3 opera sobre dados reais.
- O mapeamento V2↔V3 vive **só aqui** (fonte única) — sem campo `id_v2` no frontmatter.
  A futura ponte kernel↔BRAIN lê esta tabela.
- Fan-out: Construtor com 3 filhos (Backend/Frontend/DevOps), todos `latente` → 0 ativos,
  dentro do cap. Ativá-los todos + um 4º seria barrado pelo verificador/registrar.

## Opções rejeitadas (e por quê)
- **Campo `id_v2` em cada bloco:** espalharia o mapeamento por 6 arquivos (verdade em
  vários lugares). A tabela acima é a fonte única.
- **Migrar backend/frontend/devops como NC-1:** contradiz a função real (donos de
  domínio) e a topologia da sub-rede de Construção (§7.3).

## Relacionado
[[Decisoes/ADR-0003-padrao-registro-agentes]] · [[Decisoes/ADR-0004-arquitetura-core-v3]] ·
[[Problemas/PROB-0002-registries-divergentes]]
