#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
registrar_agente.py — funcao canonica de criacao de agente no BRAIN (ADR-0003).

Equivale ao create_agent(parent, level, mission, inherited_context) da SMRNC.
Garante que o agente NAO nasce malformado: calcula geracao = pai.geracao+1, herda a
linhagem do pai, escreve o link [[Agentes/<criador>]] e valida NC/fan-out ANTES de
gravar. Apos gravar, recomenda rodar o verificador.

Uso:
  python _Scripts/registrar_agente.py --criador Auditor --nc 3 \
         --nome "Auditoria-de-Codigo" --missao "Auditar qualidade do codigo" \
         [--estado latente] [--inherited "Foo,Bar"] [--vault <path>]
"""
import argparse
import os
import re
import sys
from datetime import date


def frontmatter(txt):
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip()
    return fm


def carregar_agentes(adir):
    out = {}
    for r, _, fs in os.walk(adir):
        for f in fs:
            if f.endswith(".md"):
                fm = frontmatter(open(os.path.join(r, f), encoding="utf-8", errors="replace").read())
                if fm.get("tipo") == "agente":
                    out[f[:-3]] = fm
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--criador", required=True)
    ap.add_argument("--nc", type=int, required=True)
    ap.add_argument("--nome", required=True)
    ap.add_argument("--missao", required=True)
    ap.add_argument("--estado", default="latente")
    ap.add_argument("--inherited", default="")
    ap.add_argument("--vault", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args()

    adir = os.path.join(a.vault, "Agentes")
    agentes = carregar_agentes(adir)

    if a.criador not in agentes:
        sys.exit("[ERRO] criador %r nao existe em Agentes/. Aborta." % a.criador)
    pai = agentes[a.criador]
    pg, pnc = int(pai.get("geracao", 0)), int(pai.get("nc", 0))
    # G1/G2/G3 sao exclusivas da Trindade; filho de G2/G3 (nao-Trindade) comeca em G4.
    geracao = max(pg + 1, 4)
    linhagem = pai.get("linhagem", "").strip()

    # Invariantes ANTES de gravar (ADR-0003)
    if not (a.nc < pnc):
        sys.exit("[ERRO] nc=%d nao e < nc do criador (%d). Aborta." % (a.nc, pnc))
    ativos = sum(1 for fm in agentes.values()
                 if fm.get("criado_por", "").strip() == a.criador and fm.get("estado", "").strip() == "ativo")
    if a.estado == "ativo" and ativos >= 3:
        sys.exit("[ERRO] fan-out: %s ja tem 3 filhos ativos. Aborta." % a.criador)
    slug = a.nome.replace(" ", "-")
    destino = os.path.join(adir, slug + ".md")
    if os.path.exists(destino):
        sys.exit("[ERRO] %s ja existe. Aborta." % destino)
    inh = [x.strip() for x in a.inherited.split(",") if x.strip()]
    for ic in inh:
        if ic not in agentes:
            sys.exit("[ERRO] inherited_context %r nao existe. Aborta." % ic)

    conteudo = """---
tipo: agente
nome: {nome}
nc: {nc}
geracao: {geracao}
criado_por: {criador}
linhagem: {linhagem}
estado: {estado}
trindade: false
papel: ""
inherited_context: [{inh}]
tags: [agente]
---

# {nome} — NC-{nc} / G{geracao}

**Criado por:** [[Agentes/{criador}]]

## Bloco de contexto
{missao}

## Estado
- **estado:** {estado}

## Historico (pratica que sedimenta identidade)
- {hoje} — Registrado por registrar_agente.py (ADR-0003).

## 🔗 Cadeia de atualizacao
> Ao mudar este bloco: 1. frontmatter `estado:` · 2. daily de hoje · 3. [[STATUS]].
""".format(nome=a.nome, nc=a.nc, geracao=geracao, criador=a.criador, linhagem=linhagem,
           estado=a.estado, inh=", ".join(inh), missao=a.missao, hoje=date.today().isoformat())

    with open(destino, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("[OK] Agente criado: %s (NC-%d/G%d, linhagem=%s, criado_por=%s)"
          % (os.path.relpath(destino, a.vault), a.nc, geracao, linhagem, a.criador))
    print("     Rode agora: python _Scripts/verificar_integridade.py")


if __name__ == "__main__":
    main()
