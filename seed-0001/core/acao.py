#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
core.acao — Ritual de A(n): registra a acao no Diario e roda o verificador.

Fecha o loop SMRNC C(n) -> A(n) -> C(n+1):
  - A(n) e uma acao de um agente EM OPERACAO (ativo) que muda a vault.
  - registrar_acao(): grava a acao no Diario/ de hoje (cria a daily se faltar) e
    espelha linha datada no 'Historico' do bloco do agente autor (P8 — ADR-0003
    desta instancia: identidade-por-pratica sedimenta sozinha), com a guarda
    anti-truncamento do PROB-0003: bloco suspeito -> espelho aborta sem escrever.
  - verificar(): roda o verificador de integridade (gate, exit 1).
  - o commit NAO e executado aqui: e da Lei Zero, no ambiente autoritativo (SISTEMA §6).
    Devolvemos a mensagem de commit sugerida.

Invariante imposto: so agente 'ativo' produz A(n) (distincao existencia vs. operacao).

Uso: python -m core.acao --agente Auditor --desc "..." [--tipo acao] [--hoje AAAA-MM-DD]
"""
from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Optional, Tuple

from .estado import Agente, BrainState, VAULT_PADRAO

SECAO = "## 📒 Registro de A(n)"
SECAO_HISTORICO = "## Historico (pratica que sedimenta identidade)"
SECAO_FINAL_BLOCO = "Cadeia de atualiza"  # guarda anti-truncamento (PROB-0003; como em ciclo_vida)
_DIAS = ["segunda-feira", "terca-feira", "quarta-feira", "quinta-feira",
         "sexta-feira", "sabado", "domingo"]


@dataclass
class ResultadoAcao:
    daily: Path
    verificador_ok: bool
    verificador_saida: str
    commit_sugerido: str


def _daily_path(hoje: date, vault: Path) -> Path:
    return vault / "Diario" / hoje.strftime("%Y-%m") / (hoje.isoformat() + ".md")


def garantir_daily(hoje: date, vault: Path) -> Path:
    """Cria a daily de hoje a partir do template (placeholders resolvidos) se faltar."""
    p = _daily_path(hoje, vault)
    if not p.exists():
        tpl = (vault / "_Templates" / "daily.md").read_text(encoding="utf-8")
        iso = hoje.isocalendar()
        txt = (tpl
               .replace("{{date:YYYY-MM-DD}}", hoje.isoformat())
               .replace("{{date:gggg-[W]WW}}", "%04d-W%02d" % (iso[0], iso[1]))
               .replace("{{date:DD/MM/YYYY}}", hoje.strftime("%d/%m/%Y"))
               .replace("{{date:dddd}}", _DIAS[hoje.weekday()]))
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
    return p


def espelhar_historico(a: Agente, descricao: str, hoje: date) -> Optional[str]:
    """P8 (ADR-0003): espelha a A(n) como linha datada no 'Historico' do bloco do
    agente autor. Reusa a guarda anti-truncamento de ciclo_vida._escrever_estado
    (PROB-0003 regra 2): conteudo lido sem a secao final -> aborta sem escrever
    (o read-modify-write persistiria a perda). Devolve erro, ou None se espelhou."""
    txt = a.path.read_text(encoding="utf-8")
    if SECAO_FINAL_BLOCO not in txt:
        return ("conteudo lido de %s nao termina na secao 'Cadeia de atualizacao' — "
                "leitura truncada? (PROB-0003) Nada foi escrito no bloco." % a.path)
    if SECAO_HISTORICO not in txt:
        return "secao %r ausente no bloco de %s — nada foi escrito." % (SECAO_HISTORICO, a.nome)
    linha = "- %s — %s" % (hoje.isoformat(), descricao)
    i = txt.index(SECAO_HISTORICO) + len(SECAO_HISTORICO)
    prox = txt.find("\n## ", i)  # proxima secao ('Cadeia de atualizacao'): espelho entra antes dela
    corpo, resto = (txt[:prox], txt[prox:]) if prox != -1 else (txt, "")
    with open(a.path, "w", encoding="utf-8", newline="\n") as f:
        f.write(corpo.rstrip() + "\n" + linha + "\n" + resto)
    return None


def registrar_acao(agente: str, descricao: str, hoje: Optional[date] = None,
                   vault: Path = VAULT_PADRAO) -> Tuple[Optional[Path], Optional[str]]:
    hoje = hoje or date.today()
    vault = Path(vault)
    st = BrainState.carregar(vault)
    a = st.agentes.get(agente)
    if not a:
        return None, "agente %r nao existe na rede" % agente
    if not a.operacional:
        return None, "agente %r nao esta 'ativo' — A(n) requer operacao (ative-o antes)" % agente
    p = garantir_daily(hoje, vault)
    txt = p.read_text(encoding="utf-8")
    linha = "- %s · %s (NC-%s/G%s) · %s" % (
        datetime.now().strftime("%H:%M:%S"), agente, a.nc, a.geracao, descricao)
    if SECAO in txt:
        txt = txt.replace(SECAO, SECAO + "\n" + linha, 1)
    else:
        txt = txt.rstrip() + "\n\n" + SECAO + "\n" + linha + "\n"
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)
    err = espelhar_historico(a, descricao, hoje)
    if err:
        return None, ("A(n) esta na daily (%s), mas o espelho no Historico do bloco "
                      "do agente ABORTOU: %s" % (p.relative_to(vault), err))
    return p, None


def verificar(hoje: date, vault: Path) -> Tuple[bool, str]:
    script = Path(vault) / "_Scripts" / "verificar_integridade.py"
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, str(script), str(vault), "--hoje", hoje.isoformat()],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    return r.returncode == 0, r.stdout


def ritual(agente: str, descricao: str, tipo: str = "acao", hoje: Optional[date] = None,
           vault: Path = VAULT_PADRAO) -> Tuple[Optional[ResultadoAcao], Optional[str]]:
    hoje = hoje or date.today()
    p, err = registrar_acao(agente, descricao, hoje, vault)
    if err:
        return None, err
    ok, saida = verificar(hoje, vault)
    commit = "evento: %s — %s: %s" % (tipo, hoje.isoformat(), descricao)
    return ResultadoAcao(p, ok, saida, commit), None


def main():
    import argparse
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--agente", required=True)
    ap.add_argument("--desc", required=True)
    ap.add_argument("--tipo", default="acao")
    ap.add_argument("--hoje", default=None)
    ap.add_argument("--vault", default=None)
    args = ap.parse_args()
    hoje = datetime.strptime(args.hoje, "%Y-%m-%d").date() if args.hoje else date.today()
    vault = Path(args.vault) if args.vault else VAULT_PADRAO

    res, err = ritual(args.agente, args.desc, args.tipo, hoje, vault)
    if err:
        print("[ERRO] " + err)
        sys.exit(1)
    print("[OK] A(n) registrada em %s" % res.daily.relative_to(vault))
    print("     verificador: %s" % ("VERDE (integridade ok)" if res.verificador_ok else "VERMELHO — corrija antes de commitar"))
    print("     commit sugerido (executar pela Lei Zero): %s" % res.commit_sugerido)
    sys.exit(0 if res.verificador_ok else 1)


if __name__ == "__main__":
    main()
