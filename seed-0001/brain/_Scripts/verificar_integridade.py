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
  6. Git: deteccao de perda (delecao real no HEAD) restrita ao subtree da vault
     (com --no-optional-locks: git de leitura nao pode criar index.lock — PROB-0004).
  7. Encoding (FASE 0.2): todo .md e UTF-8; BOM 16-bit = ERRO (bug do PowerShell '>').
  8. Core (PLANO-0001 3.1): core/ irmao da vault com estado/ciclo_vida/acao/__init__/
     README nao-vazios; ERRO se faltar ou 0 bytes.
  9. Prosa do STATUS (PLANO-0001 3.2): NC/G citados no STATUS == frontmatter do agente.
 10. Trindade (PLANO-0001 3.3): exatamente Fundador/Auditor/Construtor com trindade:true,
     NC/G 5/1 - 4/2 - 4/3, nenhum arquivado/banido.
 11. Bloco de agente completo (PROB-0003 regra 3): todo Agentes/*.md (tipo: agente)
     termina na secao 'Cadeia de atualizacao' — pega truncamento de corpo.
 12. Cascata (ADR-0011, FASE 3.2): nenhum NAO-Trindade 'ativo' sob ancestral
     nao-operacional, com escopo ate o primeiro ancestral-Trindade inclusive
     (emenda de precisao: a latencia soberana acima da Trindade nao e cascata).
 13. Heranca derivada (ADR-0010, FASE 3.1): agente com `heranca: derivada` tem
     bundle em _Derivado/ coerente com a politica (fonte unica: registrar_agente
     .heranca_esperada); bundle orfao ou divergente = ERRO. Tronco sem o campo =
     grandfathered.
 14. Tabela derivada do STATUS (PROB-0006 — primeira colisao da PROVA 4.3): o bloco
     entre marcadores TABELA-AGENTES:DERIVADA deve ser IGUAL ao que o motor gera do
     frontmatter agora (regenera em memoria via core irmao da vault e compara);
     divergencia = ERRO com instrucao de regenerar. Projecao sem check e convencao.
 15. Relatorios com autoria rastreavel (padrao da rede — ADR-0001 da linha viva,
     aprendizado da descendente agro): todo .md em Relatorios/ e 'tipo: relatorio'
     com 'autor:' resolvendo a um agente existente e 'data' AAAA-MM-DD. Pasta
     ausente/vazia = ok (nasce com o primeiro relatorio).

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
        # --no-optional-locks: verificador e LEITURA; sem ele o refresh do index
        # cria index.lock e pode deixa-lo orfao sobre mount (PROB-0004).
        out = subprocess.run(["git", "--no-optional-locks", "status", "--porcelain"],
                             cwd=vault, capture_output=True, text=True, timeout=15)
    except Exception:
        avisos.append("git indisponivel — versionamento pulado")
        return
    if out.returncode != 0:
        # git falhou (ex.: objeto ilegivel em visao stale de mount) — NAO e 'limpo';
        # stdout vazio de um git quebrado virava falso verde (achado da auditoria da genese).
        detalhe = out.stderr.strip().splitlines()[-1] if out.stderr.strip() else "erro desconhecido"
        avisos.append("git status FALHOU (%s) — versionamento NAO verificado" % detalhe)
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


def _agentes_frontmatter(vault):
    """Carrega o frontmatter de todos os blocos de agente (fonte unica p/ os checks)."""
    ddir = os.path.join(vault, "Agentes")
    agentes = {}
    if not os.path.isdir(ddir):
        return agentes
    for r, _, fs in os.walk(ddir):
        for f in fs:
            if not f.endswith(".md"):
                continue
            fm = frontmatter(ler(os.path.join(r, f)))
            if fm.get("tipo") == "agente":
                agentes[f[:-3]] = fm
    return agentes


def check_agentes_linhagem(vault):
    """Invariantes de genealogia (ADR-0003): cadeia, NC, linhagem, fan-out, herança."""
    agentes = _agentes_frontmatter(vault)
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


def check_encoding(vault, arquivos):
    """FASE 0.2 (PLANO_NEXUS_SEED): todo .md deve ser UTF-8; BOM 16-bit = ERRO.
    Teria pego o INDEX corrompido pelo '>' do PowerShell (grava UTF-16)."""
    ruins, boms = [], []
    for p in arquivos:
        rel = os.path.relpath(p, vault)
        with open(p, "rb") as f:
            raw = f.read()
        if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
            ruins.append("%s (BOM UTF-16)" % rel)
            continue
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            ruins.append("%s (nao decodifica como UTF-8)" % rel)
            continue
        if raw[:3] == b"\xef\xbb\xbf":
            boms.append(rel)
    if ruins:
        erros.append("Encoding violado — .md deve ser UTF-8 sem BOM 16-bit (FASE 0.2):\n      "
                     + "\n      ".join(sorted(ruins)))
    else:
        oks.append("Todos os .md sao UTF-8 (sem BOM 16-bit)")
    if boms:
        avisos.append("BOM UTF-8 (quebra o parser de frontmatter): " + ", ".join(sorted(boms)))


def check_core(vault):
    """PLANO-0001 3.1: o core/ irmao da vault deve conter estado/ciclo_vida/acao/
    __init__/README nao-vazios. A regressao 'acao.py com 0 bytes' era invisivel
    porque o verificador so auditava brain/."""
    core_dir = os.path.join(os.path.dirname(os.path.abspath(vault)), "core")
    if not os.path.isdir(core_dir):
        erros.append("check_core: core/ nao encontrado ao lado da vault (%s)" % core_dir)
        return
    problemas = []
    for f in ("estado.py", "ciclo_vida.py", "acao.py", "__init__.py", "README.md"):
        p = os.path.join(core_dir, f)
        if not os.path.isfile(p):
            problemas.append("core/%s ausente" % f)
        elif os.path.getsize(p) == 0:
            problemas.append("core/%s com 0 bytes" % f)
    if problemas:
        erros.append("Integridade do core/ (PLANO-0001 3.1):\n      " + "\n      ".join(problemas))
    else:
        oks.append("core/ integro (estado/ciclo_vida/acao/__init__/README nao-vazios)")


NC_G_TOKEN = re.compile(r"NC-(\d+)\s*/\s*G(\d+)")


def check_status_prosa(vault):
    """PLANO-0001 3.2: todo NC-x/Gy citado no STATUS (prosa/tabela) deve bater com o
    frontmatter do agente citado na mesma linha (pareia com o nome mais proximo a
    esquerda do token; token sem agente na linha fica fora de escopo)."""
    p = os.path.join(vault, "STATUS.md")
    agentes = _agentes_frontmatter(vault)
    if not os.path.isfile(p) or not agentes:
        return
    padrao_nomes = re.compile(r"\b(%s)\b" % "|".join(map(re.escape, sorted(agentes))))
    problemas = []
    for ln, linha in enumerate(ler(p).splitlines(), 1):
        toks = list(NC_G_TOKEN.finditer(linha))
        if not toks:
            continue
        nomes_pos = [(m.start(), m.group(1)) for m in padrao_nomes.finditer(linha)]
        for t in toks:
            cands = [(pos, nome) for pos, nome in nomes_pos if pos < t.start()]
            if not cands:
                continue
            nome = max(cands)[1]
            fm = agentes[nome]
            if str(_int(fm.get("nc"))) != t.group(1) or str(_int(fm.get("geracao"))) != t.group(2):
                problemas.append("linha %d: %s citado como NC-%s/G%s; frontmatter diz NC-%s/G%s"
                                 % (ln, nome, t.group(1), t.group(2), fm.get("nc"), fm.get("geracao")))
    if problemas:
        erros.append("Prosa do STATUS x frontmatter (PLANO-0001 3.2):\n      " + "\n      ".join(problemas))
    else:
        oks.append("Prosa do STATUS coerente com o frontmatter (NC/G)")


TRINDADE_ESPERADA = {"Fundador": (5, 1), "Auditor": (4, 2), "Construtor": (4, 3)}


def check_trindade(vault):
    """PLANO-0001 3.3: exatamente Fundador/Auditor/Construtor com trindade:true,
    NC/G 5/1 - 4/2 - 4/3, nenhum arquivado/banido (a Trindade nunca arquiva)."""
    agentes = _agentes_frontmatter(vault)
    if not agentes:
        return
    problemas = []
    com_flag = {n for n, fm in agentes.items()
                if str(fm.get("trindade", "")).strip().lower() == "true"}
    for nome, (nc, g) in sorted(TRINDADE_ESPERADA.items()):
        fm = agentes.get(nome)
        if fm is None:
            problemas.append("%s ausente da rede" % nome)
            continue
        if nome not in com_flag:
            problemas.append("%s sem trindade:true" % nome)
        if _int(fm.get("nc")) != nc or _int(fm.get("geracao")) != g:
            problemas.append("%s: NC-%s/G%s != esperado NC-%d/G%d"
                             % (nome, fm.get("nc"), fm.get("geracao"), nc, g))
        est = fm.get("estado", "").strip()
        if est.startswith("arquivado") or est == "banido":
            problemas.append("%s em estado proibido para a Trindade: %s" % (nome, est))
    for nome in sorted(com_flag - set(TRINDADE_ESPERADA)):
        problemas.append("%s com trindade:true indevido (Trindade = Fundador/Auditor/Construtor)" % nome)
    if problemas:
        erros.append("Saude da Trindade (PLANO-0001 3.3):\n      " + "\n      ".join(problemas))
    else:
        oks.append("Trindade integra (trindade:true, NC/G 5/1-4/2-4/3)")


def check_bloco_agente(vault):
    """PROB-0003 regra 3: bloco de agente completo — a ultima secao '##' de todo
    Agentes/*.md (tipo: agente) e a 'Cadeia de atualizacao'. Pega truncamento de
    corpo, que passava verde (frontmatter/nomes/links intactos)."""
    ddir = os.path.join(vault, "Agentes")
    if not os.path.isdir(ddir):
        return
    problemas = []
    for r, _, fs in os.walk(ddir):
        for f in fs:
            if not f.endswith(".md"):
                continue
            p = os.path.join(r, f)
            txt = ler(p)
            if frontmatter(txt).get("tipo") != "agente":
                continue
            headers = [l for l in txt.splitlines() if l.startswith("## ")]
            if not headers or "Cadeia de atualiza" not in headers[-1]:
                problemas.append("%s: nao termina na secao 'Cadeia de atualizacao' (truncado? PROB-0003)"
                                 % os.path.relpath(p, vault))
    if problemas:
        erros.append("Bloco de agente incompleto (PROB-0003 regra 3):\n      " + "\n      ".join(problemas))
    else:
        oks.append("Blocos de agente completos (terminam na Cadeia de atualizacao)")


def check_cascata(vault):
    """ADR-0011 (com a emenda de precisao de 2026-07-02): nenhum agente NAO-Trindade
    'ativo' sob ancestral nao-operacional. O escopo da caminhada vai ate o PRIMEIRO
    ancestral-Trindade (inclusive) — a latencia soberana acima dele (ex.: Fundador em
    repouso) nao e cascata e nao conta."""
    agentes = _agentes_frontmatter(vault)
    if not agentes:
        return
    problemas = []
    for nome, fm in sorted(agentes.items()):
        if str(fm.get("trindade", "")).strip().lower() == "true":
            continue
        if fm.get("estado", "").strip() != "ativo":
            continue
        atual = fm.get("criado_por", "").strip().strip('"')
        guarda = 0
        while atual and atual in agentes and guarda < 12:
            afm = agentes[atual]
            est = afm.get("estado", "").strip()
            trin = str(afm.get("trindade", "")).strip().lower() == "true"
            if est != "ativo":
                problemas.append("%s 'ativo' sob ancestral %s '%s' — cascata violada (ADR-0011)"
                                 % (nome, atual, est))
                break
            if trin:
                break  # primeiro ancestral-Trindade esta ativo: escopo encerrado
            atual = afm.get("criado_por", "").strip().strip('"')
            guarda += 1
    if problemas:
        erros.append("Cascata de latencia (ADR-0011) (%d):\n      " % len(problemas) + "\n      ".join(problemas))
    else:
        oks.append("Cascata coerente (nenhum ativo sob ancestral nao-operacional, ADR-0011)")


def check_heranca(vault):
    """ADR-0010: agente com `heranca: derivada` deve ter bundle em _Derivado/ igual ao
    que a politica canonica gera (fonte unica = registrar_agente.heranca_esperada).
    Bundle orfao, ausente ou divergente = ERRO. Agentes sem o campo = grandfathered."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from registrar_agente import heranca_esperada, bundle_rel, BUNDLE_DIR
    except Exception as e:
        erros.append("check_heranca: nao importou a politica de registrar_agente.py (%s)" % e)
        return
    agentes = _agentes_frontmatter(vault)
    if not agentes:
        return
    regime = {n for n, fm in agentes.items()
              if fm.get("heranca", "").strip() == "derivada"}
    problemas = []
    for nome in sorted(regime):
        bpath = os.path.join(vault, bundle_rel(nome))
        if not os.path.isfile(bpath):
            problemas.append("%s: heranca 'derivada' sem bundle (%s ausente)"
                             % (nome, bundle_rel(nome).replace(os.sep, "/")))
            continue
        txt = ler(bpath)
        secoes = {}
        for bloco in txt.split("\n## ")[1:]:
            titulo = bloco.splitlines()[0].strip()
            secoes[titulo] = WIKILINK.findall(bloco)
        cadeia_lida = next((v for k, v in secoes.items() if k.startswith("Cadeia de linhagem")), None)
        camadas_lidas = next((v for k, v in secoes.items() if k.startswith("Camadas canonicas")), None)
        cadeia_esp, camadas_esp = heranca_esperada(agentes, nome)
        if cadeia_lida != cadeia_esp:
            problemas.append("%s: cadeia do bundle %r != derivada da linhagem %r"
                             % (nome, cadeia_lida, cadeia_esp))
        if camadas_lidas != camadas_esp:
            problemas.append("%s: camadas do bundle %r != politica por NC %r"
                             % (nome, camadas_lidas, camadas_esp))
    ddir = os.path.join(vault, BUNDLE_DIR)
    if os.path.isdir(ddir):
        for f in sorted(os.listdir(ddir)):
            m = re.match(r"heranca-(.+)\.md$", f)
            if m and m.group(1) not in regime:
                problemas.append("bundle orfao: %s/%s (agente %r fora do regime 'heranca: derivada')"
                                 % (BUNDLE_DIR, f, m.group(1)))
    if problemas:
        erros.append("Heranca derivada (ADR-0010) (%d):\n      " % len(problemas) + "\n      ".join(problemas))
    else:
        oks.append("Heranca derivada coerente (%d no regime; tronco grandfathered)" % len(regime))


def check_tabela_derivada(vault):
    """PROB-0006 (primeira colisao da PROVA 4.3): a projecao derivada nao pode mentir.
    Regenera a tabela de agentes EM MEMORIA (core.estado.tabela_status do core irmao
    da vault) e compara com o bloco entre marcadores do STATUS. Divergencia = ERRO.
    STATUS sem marcadores = aviso (projecao nao verificavel)."""
    p = os.path.join(vault, "STATUS.md")
    if not os.path.isfile(p):
        return  # check_status ja reporta
    raiz = os.path.dirname(os.path.abspath(vault))
    if raiz not in sys.path:
        sys.path.insert(0, raiz)
    try:
        from core.estado import tabela_status, MARCA_TABELA_INICIO, MARCA_TABELA_FIM
    except Exception as e:
        erros.append("check_tabela_derivada: nao importou core.estado do irmao da vault (%s)" % e)
        return
    txt = ler(p)
    i, f = txt.find(MARCA_TABELA_INICIO), txt.find(MARCA_TABELA_FIM)
    if i == -1 or f == -1 or f < i:
        avisos.append("STATUS sem marcadores TABELA-AGENTES:DERIVADA — projecao nao verificavel")
        return
    bloco = txt[i + len(MARCA_TABELA_INICIO):f].strip()
    gerada = tabela_status(vault).strip()
    if bloco != gerada:
        erros.append("Tabela derivada do STATUS DIVERGE do frontmatter (PROB-0006):\n      "
                     "a projecao esta mentindo — regenerar: python -m core.estado --status-table "
                     "(da raiz da instancia)")
    else:
        oks.append("Tabela derivada do STATUS coerente com o frontmatter (PROB-0006)")


def check_relatorios(vault):
    """Padrao da rede (ADR-0001 da linha viva; aprendizado da descendente agro):
    relatorio e saida derivada DENTRO do substrato, com autoria rastreavel por
    construcao — todo .md em Relatorios/ tem tipo: relatorio, autor: resolvendo a
    um agente existente e data valida. Pasta ausente = ok."""
    ddir = os.path.join(vault, "Relatorios")
    if not os.path.isdir(ddir):
        return
    agentes = _agentes_frontmatter(vault)
    problemas, n = [], 0
    for r, _, fs in os.walk(ddir):
        for f in fs:
            if not f.endswith(".md"):
                continue
            n += 1
            rel = os.path.relpath(os.path.join(r, f), vault)
            fm = frontmatter(ler(os.path.join(r, f)))
            if fm.get("tipo") != "relatorio":
                problemas.append("%s: tipo=%r (esperado 'relatorio')" % (rel, fm.get("tipo")))
                continue
            autor = (fm.get("autor") or "").strip().strip('"')
            if not autor or autor.startswith("<"):
                problemas.append("%s: 'autor:' vazio/placeholder — autoria rastreavel e obrigatoria" % rel)
            elif autor not in agentes:
                problemas.append("%s: autor %r nao resolve a um agente da rede" % (rel, autor))
            if not re.match(r"^\d{4}-\d{2}-\d{2}$", (fm.get("data") or "").strip()):
                problemas.append("%s: 'data' ausente/invalida (AAAA-MM-DD)" % rel)
    if problemas:
        erros.append("Relatorios — autoria rastreavel (%d):\n      " % len(problemas) + "\n      ".join(problemas))
    elif n:
        oks.append("Relatorios com autoria rastreavel (%d; autor resolve a agente)" % n)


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
    check_encoding(vault, arquivos)
    check_frontmatter(vault, arquivos)
    check_links(vault, nomes)
    check_agentes_linhagem(vault)
    check_trindade(vault)
    check_bloco_agente(vault)
    check_cascata(vault)
    check_heranca(vault)
    check_status(vault)
    check_status_prosa(vault)
    check_tabela_derivada(vault)
    check_relatorios(vault)
    check_daily(vault, hoje)
    check_git(vault)
    check_core(vault)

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
