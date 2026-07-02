# core — Core BRAIN-nativo da Nexus V3

Implementa **ADR-0004** (`../brain/Decisoes/ADR-0004-arquitetura-core-v3.md`): o core da
V3 não é um daemon de mensagens (como a V2), é uma **camada fina sobre a vault BRAIN**.
O substrato é a vault; este pacote apenas expõe as operações SMRNC sobre ela.

## Princípio

| Função de kernel | Onde vive |
|------------------|-----------|
| Substrato `C(n)` | a vault `../brain/` |
| Registry | `../brain/Agentes/` — **fonte única** (sem registry.json paralelo) |
| Log de `A(n)` | git + `../brain/Diario/` |
| Integridade | `../brain/_Scripts/verificar_integridade.py` (exit 1) |
| Criação canônica | `../brain/_Scripts/registrar_agente.py` |
| Coordenação | blackboard + cadeia de atualização (sem barramento) |

## Módulos

- **`estado.py`** — `BrainState.carregar()` lê C(n) da vault: agentes (blocos de
  contexto), cadeia hereditária derivada (filho→criador), fan-out, contagem por estado.
  `python -m core.estado` imprime o snapshot da rede.
- **`ciclo_vida.py`** — `transicionar(nome, estado)` muda o `estado` do agente validando
  os invariantes SMRNC (Trindade não arquiva; NC-3 não arquiva; NC-2 só até resumido;
  ativar respeita fan-out 3). Não escreve em caso de violação.
- **`acao.py`** — ritual de `A(n)`: `ritual(agente, descricao)` registra a ação no
  `Diario/` de hoje (cria a daily se faltar) e roda o verificador. Só agente `ativo`
  produz A(n) (distinção existência vs. operação). O commit **não** é executado aqui —
  é da Lei Zero (SISTEMA §6); devolvemos a mensagem sugerida. Fecha o loop
  `C(n) → A(n) → C(n+1)`.

## Gated (Horizonte 2 — não construir antes de agentes concorrentes reais)

Serialização de escrita concorrente, locks, execução autônoma sem chat, verificação
por-escrita, barramento de eventos. Construir antes = complexidade sem uso.

## Relação com a V2

O core da V2 (`../../core/communication-kernel/`) segue rodando como rede viva e
referência de design até o core V3 provar-se. Então o V3 **substitui** a V2 — não há
ponte; os problemas operacionais da V2 (registries divergentes) morrem por construção.
