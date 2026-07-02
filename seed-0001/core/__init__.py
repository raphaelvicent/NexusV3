"""
core — Core BRAIN-nativo da Nexus V3 (ADR-0004).

Camada FINA sobre a vault BRAIN. Não é um daemon de mensagens (V2); é um conjunto de
operações SMRNC sobre o substrato:

  - core.estado.BrainState : lê C(n) (a rede) da vault. Registry = Agentes/ (fonte única).
  - core.ciclo_vida        : transições de estado com invariantes (Trindade, fan-out, NC).
  - criação canônica       : ../brain/_Scripts/registrar_agente.py
  - integridade            : ../brain/_Scripts/verificar_integridade.py
  - log de A(n)            : git + ../brain/Diario/

Coordenação = blackboard + cadeia de atualização (sem barramento). Concorrência,
locks, eventos e execução autônoma ficam gated para o Horizonte 2.

Import explícito por submódulo (evita warning de -m):
    from core.estado import BrainState
    from core.ciclo_vida import transicionar
"""
