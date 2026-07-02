#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core.estado — Leitor de C(n) do BRAIN-NEXUS V3.

Coracao do core V3 (ADR-0004): a vault BRAIN e o substrato; este modulo a le e
devolve o estado estruturado da rede. O registry e a pasta `Agentes/` — fonte unica
(mata PROB-0002 por construcao: nao ha registry.json paralelo).

Uso (da raiz NexusV3): python -m core.estado   (imprime snapshot da rede)
"""
from __future__ import annotations

import os
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

VAULT_PADRAO = Path(__file__).resolve().parent.parent / "brain"


def _frontmatter(txt: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip()
    return fm


def _lista(v: str) -> List[str]:
    v = (v or "").strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip('"').strip("'") for x in v.split(",") if x.strip()]


def _int(v) -> Optional[int]:
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return None


@dataclass
class Agente:
    """Um bloco de contexto da rede (SMRNC: agente e contexto)."""
    nome: str
    nc: Optional[int]
    geracao: Optional[int]
    criado_por: Optional[str]
    linhagem: str
    estado: str
    trindade: bool
    inherited_context: List[str]
    path: Path

    @property
    def operacional(self) -> bool:
        return self.estado == "ativo"


@dataclass
class BrainState:
    """C(n): o estado contextual da rede num instante, lido da vault."""
    agentes: Dict[str, Agente] = field(default_factory=dict)

    @classmethod
    def carregar(cls, vault: Path = VAULT_PADRAO) -> "BrainState":
        agentes: Dict[str, Agente] = {}
        adir = Path(vault) / "Agentes"
        for r, _, fs in os.walk(adir):
            for f in fs:
                if not f.endswith(".md"):
                    continue
                p = Path(r) / f
                fm = _frontmatter(p.read_text(encoding="utf-8", errors="replace"))
                if fm.get("tipo") != "agente":
                    continue
                cp = (fm.get("criado_por") or "").strip().strip('"')
                cp = None if cp in ("", "null", "None") else cp
                agentes[f[:-3]] = Agente(
                    nome=f[:-3],
                    nc=_int(fm.get("nc")),
                    geracao=_int(fm.get("geracao")),
                    criado_por=cp,
                    linhagem=(fm.get("linhagem") or "").strip(),
                    estado=(fm.get("estado") or "").strip(),
                    trindade=str(fm.get("trindade", "")).strip().lower() == "true",
                    inherited_context=_lista(fm.get("inherited_context")),
                    path=p,
                )
        return cls(agentes=agentes)

    # --- consultas derivadas (a "lista de filhos" do pai NUNCA e armazenada) ---

    def filhos(self, nome: str) -> List[Agente]:
        return [a for a in self.agentes.values() if a.criado_por == nome]

    def raizes(self) -> List[Agente]:
        return [a for a in self.agentes.values() if a.criado_por is None]

    def fan_out_ativos(self, nome: str) -> int:
        return sum(1 for a in self.filhos(nome) if a.operacional)

    def por_estado(self) -> Counter:
        return Counter(a.estado for a in self.agentes.values())

    def ativos(self) -> List[Agente]:
        return [a for a in self.agentes.values() if a.operacional]

    def arvore_texto(self) -> str:
        linhas: List[str] = []

        def render(a: Agente, depth: int):
            flag = " [ativo]" if a.operacional else ""
            ramo = ("    " * (depth - 1) + "└─ ") if depth else ""
            linhas.append("%s%s  (NC-%s/G%s, %s)%s" % (
                ramo, a.nome, a.nc, a.geracao, a.linhagem, flag))
            for filho in sorted(self.filhos(a.nome), key=lambda x: x.nome):
                render(filho, depth + 1)

        for raiz in sorted(self.raizes(), key=lambda x: (x.geracao or 0)):
            render(raiz, 0)
        return "\n".join(linhas)


def indice_adrs(vault: Path = VAULT_PADRAO) -> str:
    """Indice DERIVADO das ADRs, gerado do frontmatter (fonte unica = os proprios ADRs).
    Projecao no sentido do ADR-0008: NAO editar a mao; regenerar com --adr-index."""
    ddir = Path(vault) / "Decisoes"
    itens = []
    for r, _, fs in os.walk(ddir):
        for f in sorted(fs):
            if not f.endswith(".md"):
                continue
            fm = _frontmatter(Path(r, f).read_text(encoding="utf-8", errors="replace"))
            if fm.get("tipo") != "adr":
                continue
            g = lambda k: (fm.get(k) or "").strip().strip('"').strip("'")
            itens.append((g("id") or f[:-3], f[:-3], g("titulo"), g("status"), g("data")))
    itens.sort(key=lambda x: x[0])
    out = [
        "---", "tipo: indice", "gerado_por: core.estado --adr-index",
        "tags: [indice, decisoes, derivado]", "---", "",
        "# 📐 Índice de Decisões (ADRs) — DERIVADO", "",
        "> **Não editar à mão.** Projeção do frontmatter das ADRs (fonte única = cada ADR;",
        "> ADR-0008). Regenerar: `python -m core.estado --adr-index` (escreve UTF-8).",
        "", "| ID | Decisão | Status | Data |", "|----|---------|--------|------|",
    ]
    for _id, base, tit, status, data in itens:
        out.append("| [[Decisoes/%s\\|%s]] | %s | %s | %s |" % (base, _id, tit or "—", status or "—", data or "—"))
    out.append("")
    out.append("_%d decisões registradas._" % len(itens))
    return "\n".join(out) + "\n"


# --- motor de projecoes derivadas (FASE 1.2; ADR-0008) -------------------------
# Fonte unica = frontmatter. Projecao e gerada, marcada como derivada e regeneravel;
# escreve sempre UTF-8 (nunca via shell — PROB do INDEX em UTF-16).

MARCA_TABELA_INICIO = "<!-- TABELA-AGENTES:DERIVADA:INICIO -->"
MARCA_TABELA_FIM = "<!-- TABELA-AGENTES:DERIVADA:FIM -->"


def escrever_projecao(destino: Path, conteudo: str) -> None:
    """Projecao-ARQUIVO: o arquivo inteiro e derivado (ex.: Decisoes/INDEX.md).
    newline='\\n': grava LF mesmo no Windows (sem isso, o python grava CRLF e o
    arquivo fica 'M' de stat ate o proximo git add — ruido de canal)."""
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(conteudo)


def substituir_bloco(arquivo: Path, inicio: str, fim: str, novo: str) -> None:
    """Projecao-BLOCO: regenera so o trecho entre marcadores de um arquivo vivo
    (ex.: tabela de agentes no STATUS). Falha alto se os marcadores faltarem —
    nao adivinha onde escrever."""
    arquivo = Path(arquivo)
    txt = arquivo.read_text(encoding="utf-8")
    i, f = txt.find(inicio), txt.find(fim)
    if i == -1 or f == -1 or f < i:
        raise SystemExit("[ERRO] marcadores da projecao ausentes/invertidos em %s" % arquivo)
    novo_txt = txt[: i + len(inicio)] + "\n" + novo + "\n" + txt[f:]
    with open(arquivo, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(novo_txt)


def tabela_status(vault: Path = VAULT_PADRAO) -> str:
    """Tabela de agentes do STATUS, DERIVADA do frontmatter (FASE 1.1; mata a
    duplicacao manual que o proprio STATUS reconhecia). Ordem genealogica (arvore);
    criado_por nulo rende '— (nexus init)'."""
    st = BrainState.carregar(vault)
    linhas = [
        "| Agente | NC/Geração | Criado por | Linhagem | Estado |",
        "|--------|-----------|-----------|----------|--------|",
    ]

    def render(a: Agente):
        criador = a.criado_por if a.criado_por else "— (nexus init)"
        linhas.append("| [[Agentes/%s]] | NC-%s/G%s | %s | %s | %s |" % (
            a.nome, a.nc, a.geracao, criador, a.linhagem, a.estado))
        for filho in sorted(st.filhos(a.nome), key=lambda x: x.nome):
            render(filho)

    for raiz in sorted(st.raizes(), key=lambda x: (x.geracao or 0)):
        render(raiz)
    return "\n".join(linhas)


def main():
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    argv = sys.argv[1:]
    vault = VAULT_PADRAO
    if "--vault" in argv:
        # Observacao READ-ONLY de outra instancia (FASE 4: a ancestral observa a
        # semente sem interferir). Por construcao, --vault nao combina com flags de
        # projecao (que escrevem): projecao de uma vault se regenera com o core
        # irmao DELA, nunca daqui.
        i = argv.index("--vault")
        vault = Path(argv[i + 1]).resolve()
        if "--adr-index" in argv or "--status-table" in argv:
            print("[ERRO] --vault e observacao read-only; projecoes se regeneram "
                  "com o core da propria instancia (ADR-0009: zero interferencia)")
            sys.exit(1)
    if "--adr-index" in argv:
        destino = VAULT_PADRAO / "Decisoes" / "INDEX.md"
        escrever_projecao(destino, indice_adrs())
        print("INDEX.md gerado em UTF-8: %s" % destino)
        return
    if "--status-table" in argv:
        destino = VAULT_PADRAO / "STATUS.md"
        substituir_bloco(destino, MARCA_TABELA_INICIO, MARCA_TABELA_FIM, tabela_status())
        print("Tabela de agentes regenerada no STATUS (derivada do frontmatter, UTF-8): %s" % destino)
        return
    st = BrainState.carregar(vault)
    print("=" * 60)
    if vault == VAULT_PADRAO:
        print("C(n) — estado da rede NEXUS V3 (lido do BRAIN)")
    else:
        print("C(n) — observacao read-only da vault: %s" % vault)
    print("=" * 60)
    print("Agentes (registry = Agentes/, fonte unica): %d" % len(st.agentes))
    print("\nCadeia hereditaria:")
    print(st.arvore_texto())
    print("\nPor estado: " + ", ".join("%s=%d" % (k, v) for k, v in st.por_estado().items()))
    print("Operacionais (ativos): %d" % len(st.ativos()))


if __name__ == "__main__":
    main()
