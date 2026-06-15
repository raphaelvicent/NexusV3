#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core.ciclo_vida — Transicoes de estado do agente, com os invariantes da SMRNC.

Opera sobre o BRAIN (frontmatter `estado:` e a verdade). Valida ANTES de escrever:
  - Trindade nunca arquiva nem e banida (so ativo/latente).
  - NC-3 nunca arquiva (pilares de dominio — Princ. §11.3).
  - NC-2 arquiva no maximo ate 'arquivado-resumido' (nunca 'esquecido').
  - Ativar respeita o fan-out 3 (max 3 filhos ativos por criador).

Retorna (ok, erro). Nao corrompe a vault: em violacao, nada e escrito.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Optional, Tuple

from .estado import BrainState, Agente

ESTADOS_VALIDOS = {
    "ativo", "latente",
    "arquivado-vivo", "arquivado-resumido", "arquivado-esquecido",
    "banido",
}


def _escrever_estado(path: Path, novo: str) -> None:
    txt = path.read_text(encoding="utf-8")
    novo_txt, n = re.subn(r"(?m)^estado:\s*.*$", "estado: %s" % novo, txt, count=1)
    if n == 0:
        raise ValueError("campo 'estado:' nao encontrado no frontmatter de %s" % path)
    path.write_text(novo_txt, encoding="utf-8")


def validar(state: BrainState, a: Agente, novo: str) -> Optional[str]:
    if novo not in ESTADOS_VALIDOS:
        return "estado invalido: %r" % novo
    if a.trindade and novo not in {"ativo", "latente"}:
        return "%s e da Trindade: nao arquiva nem e banido (so ativo/latente)" % a.nome
    if a.nc == 3 and novo.startswith("arquivado"):
        return "%s e NC-3 (pilar de dominio): nao arquiva (SMRNC §11.3)" % a.nome
    if a.nc == 2 and novo == "arquivado-esquecido":
        return "%s e NC-2: arquiva no maximo ate 'arquivado-resumido'" % a.nome
    if novo == "ativo" and not a.operacional and a.criado_por:
        if state.fan_out_ativos(a.criado_por) >= 3:
            return "fan-out: %s ja tem 3 filhos ativos (cap operacional)" % a.criado_por
    return None


def transicionar(nome: str, novo: str, vault=None) -> Tuple[bool, Optional[str]]:
    state = BrainState.carregar(vault) if vault else BrainState.carregar()
    a = state.agentes.get(nome)
    if not a:
        return False, "agente %r nao existe" % nome
    erro = validar(state, a, novo)
    if erro:
        return False, erro
    _escrever_estado(a.path, novo)
    return True, None


def main():
    import argparse, sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("nome")
    ap.add_argument("estado")
    ap.add_argument("--vault", default=None)
    args = ap.parse_args()
    ok, erro = transicionar(args.nome, args.estado, Path(args.vault) if args.vault else None)
    print("[OK] %s -> %s" % (args.nome, args.estado) if ok else "[ERRO] %s" % erro)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
