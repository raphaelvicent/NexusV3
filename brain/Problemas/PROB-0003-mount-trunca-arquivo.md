---
tipo: problema
id: PROB-0003
titulo: "Read-modify-write sobre mount dessincronizado trunca arquivo (perda de dados)"
status: aberto
severidade: alta
descoberto_em: 2026-06-15
resolvido_em: null
tags: [problema, canal, integridade, perda-de-dados]
---

# PROB-0003 — Read-modify-write sobre mount dessincronizado trunca arquivo

## Sintoma
O perfil `brain/Agentes/Jurista.md` perdeu o corpo: ficou truncado em ~26 linhas (da seção
"Fronteira" em diante, tudo apagado) logo após a transição de ativação. A Lei Zero percebeu
o conteúdo desaparecer com o arquivo aberto no Obsidian. O `estado: ativo` (frontmatter)
permaneceu — só o corpo (a persona) se perdeu.

## Diagnóstico (arquivo:linha)
- A transição `python -m core.ciclo_vida Jurista ativo` faz **read-modify-write**:
  `core/ciclo_vida.py:_escrever_estado` lê o arquivo inteiro, troca a linha `estado:` por
  regex e **regrava o arquivo inteiro**.
- O mount do sandbox estava servindo uma **cópia truncada (~26 linhas)** do `Jurista.md` — o
  mesmo gremlin de sync já observado nesta sessão (o arquivo apareceu truncado no diagnóstico
  do `.git/index`, enquanto a fonte-de-verdade tinha 71 linhas).
- Logo: o ciclo_vida leu 26 linhas → regravou 26 linhas → **truncamento persistido no disco**.
- Agravante: o arquivo estava **aberto no Obsidian** (buffer do editor concorrendo com a
  escrita externa).
- O verificador **não pegou**: truncar o *corpo* de um bloco não quebra frontmatter, nomes
  nem links — passou VERDE sobre o arquivo já danificado.

## Causa raiz
Operação read-modify-write (ler-arquivo-inteiro → regravar-inteiro) sobre um mount/sync
**não-confiável** que pode servir leituras truncadas. Quando a leitura vem truncada, a
reescrita persiste a truncagem. Mesma classe de falha que corrompeu o `.git/index` nesta
sessão — a raiz é o **canal** (sync do mount), não a lógica do substrato.

## Tentativas que falharam
- A transição "rodou" (`[OK] Jurista -> ativo`) e o verificador ficou **verde** — os dois
  sinais de saúde passaram sobre um arquivo já truncado. **Demonstrado ≠ provado:** "rodou +
  verde" não garantiu integridade do conteúdo.

## Solução
- **Imediata (feita):** perfil restaurado por reescrita completa via fonte-de-verdade, com
  `estado: ativo` preservado.
- **Estrutural (pendente):** endurecer o canal (PLANO_NEXUS_SEED FASE 0) e tornar o
  read-modify-write seguro.

## Regra de prevenção
1. **Não manter arquivos da vault abertos em editor (Obsidian) durante escritas do
   ferramental/sandbox.** Após escrita externa, **recarregar do disco** — nunca salvar buffer
   stale por cima.
2. **Read-modify-write (ciclo_vida; potencialmente acao/registrar) só sobre mount confiável**,
   ou **validar integridade antes de regravar** (ex.: ciclo_vida aborta se o conteúdo lido
   não terminar com a seção esperada / vier suspeito de truncamento). Preferir edição
   targeted via fonte-de-verdade a regravar o arquivo inteiro lido do mount.
3. **Verificador (FASE 3) deve checar completude de bloco de agente** (todo `Agentes/*.md`
   tem as seções mínimas / termina na "Cadeia de atualização") → ERRO. Teria pegado este caso.
4. **FASE 0 (canal) sobe à prioridade máxima** — o gremlin escalou de CRLF → truncar `.md` →
   corromper `.git/index` → **perda de dados**. Relacionado: [[Problemas/PROB-0002-registries-divergentes]].

## Manifestação nova (2026-07-01 — execução stale; verde falso)

- O mount serviu `brain/_Scripts/verificar_integridade.py` **recém-editado pela
  fonte-de-verdade** com o conteúdo novo **clipado no tamanho antigo** (stat no mount:
  mtime/size da versão pré-edição; arquivo cortado no meio de um token). A versão clipada
  era sintaticamente válida e **sem o bloco `main()`** → `python` saiu com **EXIT=0 e
  nenhum relatório**: um **verde falso do próprio gate**.
- Reescrita atômica completa + >60s de espera **não** convergiram o mount. Arquivos
  **novos** (`.gitattributes`, cópias em `outputs/`) sincronizaram corretamente — o defeito
  atinge **edição de arquivo existente** (metadata stale), não criação.
- Contorno desta sessão: conteúdo replicado como **arquivo novo** fora da vault + testes em
  **cópia** em `/tmp`; o verde vinculante roda no ambiente autoritativo.

## Regra de prevenção (adição 2026-07-01)

5. **Não executar nem validar arquivo recém-editado a partir do mount** sem conferir
   completude contra a fonte-de-verdade (tamanho + fim do arquivo). Exit code sem o
   relatório completo **não é verde**. O verde que gateia o commit é o do **ambiente
   autoritativo** (Lei Zero). Arquivo novo sincroniza confiável; edição, não.
