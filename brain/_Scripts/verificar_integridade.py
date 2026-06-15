#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificador de Integridade — BRAIN-NEXUS V3 (substrato de runtime).

Porta o verificador de producao do Brain MKR e soma as correcoes das analises
externas (OPUS/FABLE) e dos pareceres do AUDITOR:

  1. Nomes (ADR-0001) com normalizacao NFC: nenhum .md/pasta com acento,
     cedilha ou espaco no nome (FABLE/AUDITOR — bug NFD do blueprint corrigido).
  2. Frontmatter: todo .md tem bloco YAML com campo 'tipo'.
  3. Links [[...]] resolvem para nota existente, nas pastas operacionais
     (derivadas da estrutura, nao hardcoded — FABLE A5).
  4. STATUS: frescor (atualizado_em == daily mais recente), datas validas.
  5. Daily de 'hoje' existe (com --hoje AAAA-MM-DD p/ contornar fuso — FABLE A6).
  6. Git: deteccao de perda (delecao real no HEAD) restrita ao subtree da vault.

Exit 1 se houver ERRO; 0 caso contrario. Roda no fechar-dia.
Uso: python _Scripts/verificar_integridade.py [vault] [--hoje AAAA-MM-DD]
"""
import os
import re
import sys
import subprocess
import unicodedata
from datetime import date, datetime

WIKILINK = re.compile(r"\[\[([^\]]+?)\]\]")
PLACEHOLDER = re.compile(r"(NNNN|AAAA|YYYY|<.*?>|\{\{.*?\}\}|nome|NOME|NomeDaNota)")
IGNORAR = {".git", ".obsidian"}

erros, avisos, oks = [], [], []


def tem_acento_ou_espaco(nome: str) -> bool:
    nfc = unicodedata.normalize("NFC", nome)  # NFD -> NFC antes de checar (corrige bug do blueprint)
    if " " in nfc or "ç" in nfc or "Ç" in nfc:
        return True
    for ch in nfc:
        if unicodedata.category(ch).startswith("L") and unicodedata.decomposition(ch):
            return True
    return False


def ler(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        avisos.append("Bytes invalidos (sync incompleta?): %s" % p)
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()


def frontmatter(txt):
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, _, v = line.partition(":")
                fm[k.strip()] = v.strip()
    return fm


def pastas_operacionais(vault):
    """Derivada da estrutura: top-level dirs sem prefixo '_' e fora de IGNORAR."""
    out = []
    for d in sorted(os.listdir(vault)):
        full = os.path.join(vault, d)
        if os.path.isdir(full) and not d.startswith("_") and d not in IGNORAR:
            out.append(d)
    return out


def todas_notas(vault):
    nomes, arquivos = set(), []
    for r, ds, fs in os.walk(vault):
        ds[:] = [d for d in ds if d not in IGNORAR]
        for f in fs:
            if f.endswith(".md"):
                p = os.path.join(r, f)
                rel = os.path.relpath(p, vault).replace(os.sep, "/")[:-3]
                nomes.add(rel)
                nomes.add(rel.split("/")[-1])
                arquivos.append(p)
    return nomes, arquivos


def check_nomes(vault, arquivos):
    ruins = [os.path.relpath(p, vault) for p in arquivos if tem_acento_ou_espaco(os.path.basename(p))]
    for r, ds, _ in os.walk(vault):
        ds[:] = [d for d in ds if d not in IGNORAR]
        for d in ds:
            if tem_acento_ou_espaco(d):
                ruins.append(os.path.relpath(os.path.join(r, d), vault) + "/")
    if ruins:
        erros.append("Nomes violando ADR-0001 (acento/cedilha/espaco):\n      " + "\n      ".join(sorted(ruins)))
    else:
        oks.append("Nomes seguem a convencao (ADR-0001, NFC)")


def check_frontmatter(vault, arquivos):
    sem = [os.path.relpath(p, vault) for p in arquivos if "tipo" not in frontmatter(ler(p))]
    if sem:
        erros.append("Arquivos sem frontmatter/tipo:\n      " + "\n      ".join(sem))
    else:
        oks.append("Todos os arquivos tem frontmatter com 'tipo'")


def check_links(vault, nomes):
    alvos = []
    for pasta in pastas_operacionais(vault):
        for r, _, fs in os.walk(os.path.join(vault, pasta)):
            alvos += [os.path.join(r, f) for f in fs if f.endswith(".md")]
    for f in ("BRIEFING.md", "STATUS.md", "GLOSSARIO.md"):
        p = os.path.join(vault, f)
        if os.path.isfile(p):
            alvos.append(p)
    quebrados = []
    for p in alvos:
        for m in WIKILINK.findall(ler(p)):
            alvo = re.split(r"\\?\|", m)[0].split("#")[0].strip().rstrip("\\")
            if not alvo or alvo.endswith("/") or PLACEHOLDER.search(alvo):
                continue
            if alvo not in nomes and alvo.split("/")[-1] not in nomes:
                quebrados.append("%s -> [[%s]]" % (os.path.relpath(p, vault), alvo))
    if quebrados:
        erros.append("Links quebrados (%d):\n      " % len(quebrados) + "\n      ".join(quebrados))
    else:
        oks.append("Nenhum link quebrado nas pastas operacionais")


def check_status(vault):
    p = os.path.join(vault, "STATUS.md")
    if not os.path.isfile(p):
        erros.append("STATUS.md nao encontrado")
        return
    txt = ler(p)
    problemas = []
    fmst = frontmatter(txt)
    dailies = []
    ddir = os.path.join(vault, "Diario")
    if os.path.isdir(ddir):
        for r, _, fs in os.walk(ddir):
            for a in fs:
                mm = re.match(r"(\d{4}-\d{2}-\d{2})\.md$", a)
                if mm:
                    dailies.append(mm.group(1))
    if dailies:
        ultima = max(dailies)
        ae = fmst.get("atualizado_em", "")
        if ae and ae < ultima:
            problemas.append("frescor: atualizado_em=%s < daily mais recente=%s" % (ae, ultima))
        md = re.search(r"\*\*Data:\*\*\s*(\d{4}-\d{2}-\d{2})", txt)
        if md and md.group(1) < ultima:
            problemas.append("frescor: 'Ultimo dia registrado' %s < daily %s" % (md.group(1), ultima))
    for m in re.finditer(r"\d{4}-\d{2}-\d{2}\d+", txt):
        problemas.append("data malformada: %r" % m.group(0))
    if problemas:
        erros.append("STATUS.md (%d):\n      " % len(problemas) + "\n      ".join(sorted(set(problemas))))
    else:
        oks.append("STATUS.md coerente e fresco")


def check_daily(vault, hoje):
    p = os.path.join(vault, "Diario", hoje.strftime("%Y-%m"), hoje.isoformat() + ".md")
    if os.path.isfile(p):
        oks.append("Daily de hoje existe (%s)" % hoje.isoformat())
    else:
        avisos.append("Daily de hoje (%s) ainda nao criada" % hoje.isoformat())


def check_git(vault):
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=vault,
                             capture_output=True, text=True, timeout=15)
        if top.returncode != 0:
            avisos.append("nao e repositorio git — versionamento pulado")
            return
        root = top.stdout.strip()
        prefix = os.path.relpath(vault, root).replace(os.sep, "/")
        out = subprocess.run(["git", "status", "--porcelain"], cwd=vault,
                             capture_output=True, text=True, timeout=15)
    except Exception:
        avisos.append("git indisponivel — versionamento pulado")
        return
    linhas = [l for l in out.stdout.splitlines() if l.strip()
              and l[3:].strip().strip('"').startswith(prefix)]
    perdas = [l[3:] for l in linhas if l[:2] in (" D", "D ")]
    if perdas:
        erros.append("Arquivos DELETADOS sem commit no subtree da vault:\n      " + "\n      ".join(perdas))
    if linhas:
        avisos.append("%d mudanca(s) nao commitada(s) no subtree da vault — commitar ao fechar" % len(linhas))
    else:
        oks.append("Subtree da vault limpo (tudo commitado)")


def _parse_lista(v):
    v = (v or "").strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip('"').strip("'") for x in v.split(",") if x.strip()]


def _int(v, default=None):
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return default


def check_agentes_linhagem(vault):
    """Invariantes de genealogia (ADR-0003): cadeia, NC, linhagem, fan-out, herança."""
    ddir = os.path.join(vault, "Agentes")
    if not os.path.isdir(ddir):
        return
    agentes = {}
    for r, _, fs in os.walk(ddir):
        for f in fs:
            if not f.endswith(".md"):
                continue
            fm = frontmatter(ler(os.path.join(r, f)))
            if fm.get("tipo") == "agente":
                agentes[f[:-3]] = fm
    if not agentes:
        return
    problemas = []
    filhos_ativos = {}
    for nome, fm in sorted(agentes.items()):
        g = _int(fm.get("geracao"))
        nc = _int(fm.get("nc"))
        cp = fm.get("criado_por", "").strip().strip('"')
        linhagem = fm.get("linhagem", "").strip()
        # 1. criado_por resolve (nulo so p/ Fundador, geracao 1)
        if g == 1 or cp in ("", "null", "None"):
            if g != 1:
                problemas.append("%s: criado_por vazio mas geracao!=1 (orfao)" % nome)
        elif cp not in agentes:
            problemas.append("%s: criado_por=%r nao resolve a um agente (orfao/fantasma)" % (nome, cp))
        else:
            pai = agentes[cp]
            pg, pnc = _int(pai.get("geracao")), _int(pai.get("nc"))
            trin = str(fm.get("trindade", "")).strip().lower() == "true"
            # 2. cadeia (G1/G2/G3 exclusivas da Trindade; filho de G2/G3 comeca em G4)
            if g is not None and pg is not None:
                esperado = pg + 1 if trin else max(pg + 1, 4)
                if g != esperado:
                    problemas.append("%s: geracao=%s != esperado %s (G3 e reservada ao Construtor; nao-Trindade filho de G2/G3 e G4)" % (nome, g, esperado))
            # 3. NC decresce (G>=4; Trindade isenta)
            if g is not None and g >= 4 and nc is not None and pnc is not None and not (nc < pnc):
                problemas.append("%s: nc=%s nao e < nc do criador (%s)" % (nome, nc, pnc))
            # 4. linhagem herdada (G>=4)
            if g is not None and g >= 4 and linhagem != pai.get("linhagem", "").strip():
                problemas.append("%s: linhagem=%r != linhagem do criador (%r)" % (nome, linhagem, pai.get("linhagem", "").strip()))
            # fan-out: contar filho ativo sob o pai
            if fm.get("estado", "").strip() == "ativo":
                filhos_ativos[cp] = filhos_ativos.get(cp, 0) + 1
        # 6. inherited_context resolve
        for ic in _parse_lista(fm.get("inherited_context")):
            if ic not in agentes:
                problemas.append("%s: inherited_context %r nao resolve" % (nome, ic))
    # 5. fan-out 3
    for pai, n in filhos_ativos.items():
        if n > 3:
            problemas.append("%s: fan-out excedido — %d filhos ativos (max 3)" % (pai, n))
    if problemas:
        erros.append("Genealogia de agentes (ADR-0003) (%d):\n      " % len(problemas) + "\n      ".join(problemas))
    else:
        oks.append("Genealogia de agentes coerente (%d agentes, ADR-0003)" % len(agentes))


def main():
    args = [a for a in sys.argv[1:]]
    hoje = date.today()
    if "--hoje" in args:
        i = args.index("--hoje")
        hoje = datetime.strptime(args[i + 1], "%Y-%m-%d").date()
        del args[i:i + 2]
    vault = args[0] if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    nomes, arquivos = todas_notas(vault)
    check_nomes(vault, arquivos)
    check_frontmatter(vault, arquivos)
    check_links(vault, nomes)
    check_agentes_linhagem(vault)
    check_status(vault)
    check_daily(vault, hoje)
    check_git(vault)

    print("=" * 60)
    print("VERIFICADOR — BRAIN-NEXUS V3 — %s" % hoje.isoformat())
    print("=" * 60)
    for e in erros:
        print("  [X]  " + e)
    for a in avisos:
        print("  [!]  " + a)
    for o in oks:
        print("  [OK] " + o)
    print("-" * 60)
    print("Resultado: %d erro(s), %d aviso(s)." % (len(erros), len(avisos)))
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
