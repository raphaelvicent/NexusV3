#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
registrar_agente.py — funcao canonica de criacao de agente no BRAIN (ADR-0003).

Equivale ao create_agent(parent, level, mission, inherited_context) da SMRNC.
Garante que o agente NAO nasce malformado: calcula geracao = pai.geracao+1, herda a
linhagem do pai, escreve o link [[Agentes/<criador>]] e valida NC/fan-out ANTES de
gravar. Apos gravar, recomenda rodar o verificador.

HERANCA DERIVADA (ADR-0010 / FASE 3.1): todo agente criado por aqui nasce com
`heranca: derivada` no frontmatter e com um *bundle* de heranca em
`_Derivado/heranca-<nome>.md` — uma PROJECAO (ADR-0008): referencias derivadas da
linhagem (cadeia criado_por ate a raiz) e das camadas canonicas escopadas pelo NC
(ADR-0007). Referencias, nunca copias; regeneravel; nunca segunda fonte.
O verificador impoe a coerencia (check_heranca). Agentes do tronco migrado nao tem
o campo `heranca:` — grandfathered explicitamente (ADR-0009/0010).

Politica de profundidade v2 (ADR-0002 da linha viva; ajuste futuro exige ADR):
  NC>=4 -> MANIFESTO + DOUTRINA + Agentes/SISTEMA + BRIEFING + STATUS + Decisoes/INDEX
  NC==3 -> Agentes/SISTEMA + BRIEFING + STATUS  (o MANIFESTO chega pelo boot/BRIEFING)
  NC<=2 -> Agentes/SISTEMA

Uso:
  python _Scripts/registrar_agente.py --criador Auditor --nc 3 \
         --nome "Auditoria-de-Codigo" --missao "Auditar qualidade do codigo" \
         [--estado latente] [--inherited "Foo,Bar"] [--vault <path>]
  python _Scripts/registrar_agente.py --regen-heranca <Nome> [--vault <path>]
"""
import argparse
import os
import re
import sys
from datetime import date

BUNDLE_DIR = "_Derivado"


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


def _int(v, default=0):
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return default


def heranca_esperada(agentes, nome):
    """FONTE UNICA da politica de heranca (ADR-0010). Usada aqui (gerar) e pelo
    verificador (check_heranca — impor). Retorna (cadeia, camadas):
    cadeia = ancestrais via criado_por, do pai ate a raiz (links Agentes/<X>);
    camadas = canonicas escopadas pelo NC (ADR-0007, politica v1 do docstring)."""
    fm = agentes[nome]
    cadeia, atual, guarda = [], fm.get("criado_por", "").strip().strip('"'), 0
    while atual and atual not in ("null", "None") and guarda < 12:
        cadeia.append("Agentes/%s" % atual)
        atual = agentes.get(atual, {}).get("criado_por", "").strip().strip('"')
        guarda += 1
    nc = _int(fm.get("nc"))
    if nc >= 4:
        camadas = ["MANIFESTO", "DOUTRINA", "Agentes/SISTEMA", "BRIEFING", "STATUS", "Decisoes/INDEX"]
    elif nc == 3:
        camadas = ["Agentes/SISTEMA", "BRIEFING", "STATUS"]
    else:
        camadas = ["Agentes/SISTEMA"]
    return cadeia, camadas


def bundle_rel(nome):
    """Caminho vault-relativo do bundle de heranca de um agente."""
    return os.path.join(BUNDLE_DIR, "heranca-%s.md" % nome)


def gerar_bundle(vault, agentes, nome):
    """Escreve o bundle de heranca derivada do agente (projecao; UTF-8)."""
    cadeia, camadas = heranca_esperada(agentes, nome)
    fm = agentes[nome]
    linhas = [
        "---",
        "tipo: heranca-derivada",
        "agente: %s" % nome,
        "nc: %s" % fm.get("nc", ""),
        "gerado_por: registrar_agente.py (ADR-0010)",
        "tags: [heranca, derivado]",
        "---",
        "",
        "# Heranca derivada — %s (NC-%s)" % (nome, fm.get("nc", "?")),
        "",
        "> **Projecao derivada** (ADR-0008/ADR-0010) — nao editar a mao. Referencias,",
        "> nunca copias. Regenerar: `python _Scripts/registrar_agente.py"
        " --regen-heranca %s`." % nome,
        "",
        "## Cadeia de linhagem (criado_por -> raiz)",
        "",
    ]
    linhas += ["- [[%s]]" % x for x in cadeia] or ["- (raiz: sem ancestrais)"]
    linhas += ["", "## Camadas canonicas (profundidade por NC — ADR-0007)", ""]
    linhas += ["- [[%s]]" % x for x in camadas]
    linhas.append("")
    destino = os.path.join(vault, bundle_rel(nome))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas))
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--criador")
    ap.add_argument("--nc", type=int)
    ap.add_argument("--nome")
    ap.add_argument("--missao")
    ap.add_argument("--estado", default="latente")
    ap.add_argument("--inherited", default="")
    ap.add_argument("--regen-heranca", dest="regen", default=None,
                    help="so regenera o bundle de heranca do agente dado")
    ap.add_argument("--vault", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args()

    adir = os.path.join(a.vault, "Agentes")
    agentes = carregar_agentes(adir)

    if a.regen:
        if a.regen not in agentes:
            sys.exit("[ERRO] agente %r nao existe. Aborta." % a.regen)
        destino = gerar_bundle(a.vault, agentes, a.regen)
        print("[OK] bundle de heranca regenerado: %s" % os.path.relpath(destino, a.vault))
        return

    if not all([a.criador, a.nc is not None, a.nome, a.missao]):
        sys.exit("[ERRO] criacao requer --criador --nc --nome --missao. Aborta.")
    if a.criador not in agentes:
        sys.exit("[ERRO] criador %r nao existe em Agentes/. Aborta." % a.criador)
    pai = agentes[a.criador]
    pg, pnc = _int(pai.get("geracao")), _int(pai.get("nc"))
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
heranca: derivada
papel: ""
inherited_context: [{inh}]
tags: [agente]
---

# {nome} — NC-{nc} / G{geracao}

**Criado por:** [[Agentes/{criador}]]

## Bloco de contexto
{missao}

## Heranca
- **heranca:** derivada (ADR-0010) — bundle em [[{bundle}]] (projecao; regeneravel).

## Estado
- **estado:** {estado}

## Historico (pratica que sedimenta identidade)
- {hoje} — Registrado por registrar_agente.py (ADR-0003; heranca derivada ADR-0010).

## 🔗 Cadeia de atualizacao
> Ao mudar este bloco: 1. frontmatter `estado:` · 2. daily de hoje · 3. [[STATUS]].
""".format(nome=a.nome, nc=a.nc, geracao=geracao, criador=a.criador, linhagem=linhagem,
           estado=a.estado, inh=", ".join(inh), missao=a.missao,
           bundle=bundle_rel(slug).replace(os.sep, "/")[:-3],
           hoje=date.today().isoformat())

    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(conteudo)
    agentes[slug] = frontmatter(conteudo)
    bpath = gerar_bundle(a.vault, agentes, slug)
    print("[OK] Agente criado: %s (NC-%d/G%d, linhagem=%s, criado_por=%s)"
          % (os.path.relpath(destino, a.vault), a.nc, geracao, linhagem, a.criador))
    print("[OK] Heranca derivada gerada: %s (ADR-0010)" % os.path.relpath(bpath, a.vault))
    print("     Rode agora: python _Scripts/verificar_integridade.py")


if __name__ == "__main__":
    main()
