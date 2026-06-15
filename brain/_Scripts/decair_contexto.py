#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Decaimento de contexto — BRAIN-NEXUS V3 (o orgao simetrico ao verificador).

Responde a pergunta da FABLE ("qual e a politica de esquecimento?") e implementa,
pela primeira vez, o ciclo de vida SMRNC (Vivo->Resumido->Esquecido, Princ. §11).

Hoje: DRY-RUN conservador. Apenas APONTA candidatos a decaimento; nao modifica nada.
A poda efetiva (sintese p/ Resumido, arquivamento p/ Esquecido) so deve rodar quando
houver acervo que a justifique e politica ratificada (Lei Zero / Auditor).

Regras (SMRNC §11):
  - Trindade e NC-3 NUNCA decaem.
  - NC-2 decai no maximo ate Resumido. NC-1/NC-0 ate Esquecido.
  - Dailies e notas operacionais antigas sao candidatas a Resumido.

Uso: python _Scripts/decair_contexto.py [vault] [--dias N] [--hoje AAAA-MM-DD]
"""
import os
import re
import sys
from datetime import date, datetime, timedelta

PROTEGIDOS_TIPO = {"sistema", "briefing", "status", "glossario", "adr"}


def frontmatter(txt):
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip()
    return fm


def main():
    args = list(sys.argv[1:])
    hoje = date.today()
    dias = 60
    if "--hoje" in args:
        i = args.index("--hoje"); hoje = datetime.strptime(args[i + 1], "%Y-%m-%d").date(); del args[i:i + 2]
    if "--dias" in args:
        i = args.index("--dias"); dias = int(args[i + 1]); del args[i:i + 2]
    vault = args[0] if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    corte = hoje - timedelta(days=dias)

    candidatos = []
    for r, ds, fs in os.walk(vault):
        ds[:] = [d for d in ds if d not in {".git", ".obsidian", "_Templates", "_Scripts"}]
        for f in fs:
            if not f.endswith(".md"):
                continue
            p = os.path.join(r, f)
            fm = frontmatter(open(p, encoding="utf-8", errors="replace").read())
            tipo = fm.get("tipo", "")
            if tipo in PROTEGIDOS_TIPO:
                continue
            if tipo == "agente" and str(fm.get("nc", "")).strip() in {"5", "4", "3"}:
                continue  # Trindade e NC-3 nunca decaem
            d = fm.get("data") or fm.get("descoberto_em") or fm.get("atualizado_em") or ""
            if re.match(r"^\d{4}-\d{2}-\d{2}$", d) and date.fromisoformat(d) < corte:
                candidatos.append((os.path.relpath(p, vault), tipo, d))

    print("=" * 60)
    print("DECAIMENTO (DRY-RUN) — BRAIN-NEXUS V3 — corte: < %s (%d dias)" % (corte, dias))
    print("=" * 60)
    if not candidatos:
        print("  Nenhum candidato a decaimento. Acervo dentro da janela.")
    else:
        print("  Candidatos a 'Resumido' (nada foi modificado):")
        for rel, tipo, d in sorted(candidatos):
            print("    [%s] %s (data %s)" % (tipo, rel, d))
    print("-" * 60)
    print("DRY-RUN: nenhuma modificacao. Poda efetiva requer politica ratificada.")


if __name__ == "__main__":
    main()
