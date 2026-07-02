#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core.ciclo_vida — Transicoes de estado do agente, com os invariantes da SMRNC.

Opera sobre o BRAIN (frontmatter `estado:` e a verdade). Valida ANTES de escrever:
  - Trindade nunca arquiva nem e banida (so ativo/latente).
  - NC-3 nunca arquiva (pilares de dominio — Princ. §11.3).
  - NC-2 arquiva no maximo ate 'arquivado-resumido' (nunca 'esquecido').
  - Ativar respeita o fan-out 3 (max 3 filhos ativos por criador).
  - PRE-CONDICAO DE ATIVACAO (ADR-0011 / FASE 3.2): agente da linhagem de
    CONSTRUCAO so transita para 'ativo' com autorizacao do Auditor
    (--autorizado-por <nome>): autorizador existente, Trindade, linhagem
    auditoria, estado ativo. O eixo e assimetrico: auditoria -> construcao.
  - CASCATA DE LATENCIA (ADR-0011): transicao para 'latente' leva a subarvore
    NAO-Trindade a 'latente' junto. Membros da Trindade nunca sao arrastados
    (mudam de estado so por ato direto); a cascata para neles e nao desce alem.
  - Guarda de canal (PROB-0003 regra 2): antes de regravar, o conteudo lido
    precisa estar completo (termina na secao 'Cadeia de atualizacao');
    leitura suspeita de truncamento -> aborta sem escrever.

Retorna (ok, erro, efeitos). Nao corrompe a vault: em violacao, nada e escrito.
Uso: python -m core.ciclo_vida <Agente> <estado> [--autorizado-por <Auditor>] [--vault <path>]
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import List, Optional, Tuple

from .estado import BrainState, Agente

ESTADOS_VALIDOS = {
    "ativo", "latente",
    "arquivado-vivo", "arquivado-resumido", "arquivado-esquecido",
    "banido",
}

SECAO_FINAL = "Cadeia de atualiza"  # cobre 'atualizacao' e 'atualização'


def _escrever_estado(path: Path, novo: str) -> None:
    txt = path.read_text(encoding="utf-8")
    # Guarda de completude (PROB-0003 regra 2): nao regravar conteudo suspeito
    # de truncamento — o read-modify-write persistiria a perda.
    if SECAO_FINAL not in txt:
        raise ValueError(
            "conteudo lido de %s nao termina na secao 'Cadeia de atualizacao' — "
            "leitura truncada? (PROB-0003) Nada foi escrito." % path)
    novo_txt, n = re.subn(r"(?m)^estado:\s*.*$", "estado: %s" % novo, txt, count=1)
    if n == 0:
        raise ValueError("campo 'estado:' nao encontrado no frontmatter de %s" % path)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(novo_txt)


def _autorizacao_valida(state: BrainState, autorizado_por: Optional[str]) -> Optional[str]:
    """Valida o autorizador da ativacao de construcao (ADR-0011)."""
    if not autorizado_por:
        return ("linhagem de construcao so ativa com autorizacao do Auditor "
                "(--autorizado-por <nome>) — ADR-0011")
    aut = state.agentes.get(autorizado_por)
    if not aut:
        return "autorizador %r nao existe" % autorizado_por
    if not (aut.trindade and aut.linhagem == "auditoria"):
        return ("autorizador %r nao e o Auditor (Trindade, linhagem auditoria) — "
                "o eixo e auditoria -> construcao (ADR-0011)" % autorizado_por)
    if not aut.operacional:
        return "autorizador %r nao esta 'ativo' — autorizacao requer operacao" % autorizado_por
    return None


def validar(state: BrainState, a: Agente, novo: str,
            autorizado_por: Optional[str] = None) -> Optional[str]:
    if novo not in ESTADOS_VALIDOS:
        return "estado invalido: %r" % novo
    if a.trindade and novo not in {"ativo", "latente"}:
        return "%s e da Trindade: nao arquiva nem e banido (so ativo/latente)" % a.nome
    if a.nc == 3 and novo.startswith("arquivado"):
        return "%s e NC-3 (pilar de dominio): nao arquiva (SMRNC §11.3)" % a.nome
    if a.nc == 2 and novo == "arquivado-esquecido":
        return "%s e NC-2: arquiva no maximo ate 'arquivado-resumido'" % a.nome
    if novo == "ativo" and not a.operacional:
        if a.criado_por and state.fan_out_ativos(a.criado_por) >= 3:
            return "fan-out: %s ja tem 3 filhos ativos (cap operacional)" % a.criado_por
        if a.linhagem == "construcao":
            erro = _autorizacao_valida(state, autorizado_por)
            if erro:
                return erro
    return None


def _subarvore_cascata(state: BrainState, nome: str) -> List[Agente]:
    """Descendentes ativos NAO-Trindade a arrastar para latente (ADR-0011).
    A cascata para nos membros da Trindade: eles nao sao arrastados e a
    subarvore deles permanece sob a governanca deles."""
    arrastar: List[Agente] = []

    def desce(n: str):
        for filho in state.filhos(n):
            if filho.trindade:
                continue  # Trindade nao e arrastada; sua subarvore fica com ela
            if filho.operacional:
                arrastar.append(filho)
            desce(filho.nome)

    desce(nome)
    return arrastar


def transicionar(nome: str, novo: str, vault=None,
                 autorizado_por: Optional[str] = None
                 ) -> Tuple[bool, Optional[str], List[str]]:
    state = BrainState.carregar(vault) if vault else BrainState.carregar()
    a = state.agentes.get(nome)
    if not a:
        return False, "agente %r nao existe" % nome, []
    erro = validar(state, a, novo, autorizado_por)
    if erro:
        return False, erro, []
    efeitos: List[str] = []
    try:
        _escrever_estado(a.path, novo)
        if novo == "latente":
            for desc in _subarvore_cascata(state, nome):
                _escrever_estado(desc.path, "latente")
                efeitos.append(desc.nome)
    except ValueError as e:
        return False, str(e), efeitos
    return True, None, efeitos


def main():
    import argparse, sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("nome")
    ap.add_argument("estado")
    ap.add_argument("--autorizado-por", dest="autorizado_por", default=None)
    ap.add_argument("--vault", default=None)
    args = ap.parse_args()
    ok, erro, efeitos = transicionar(
        args.nome, args.estado,
        Path(args.vault) if args.vault else None,
        autorizado_por=args.autorizado_por)
    if ok:
        print("[OK] %s -> %s" % (args.nome, args.estado))
        for e in efeitos:
            print("     cascata: %s -> latente (ADR-0011)" % e)
    else:
        print("[ERRO] %s" % erro)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
