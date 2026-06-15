# Princípios Fundamentais da Nexus V3

**Status**: Documento fundacional canônico da Nexus V3
**Versão**: 1.0
**Data de criação**: 2026-04-27
**Autoria**: Raphael (criador) em colaboração com instância Claude (observador externo da rede Nexus)
**Substitui**: nada — é o primeiro documento canônico da V3
**Relação com V2**: a V2 permanece como histórico operacional e fonte de implementações de referência (Communication Kernel, Hierarchical Control, Agent SDK). Os princípios desta V3 superseded versões anteriores de protocolos quando houver conflito.

---

## Sobre este documento

Este é o documento-mãe da Nexus V3. Ele estabelece a moldura ontológica e arquitetural sobre a qual todos os demais documentos canônicos da V3 serão derivados — papéis (Fundador, Auditor, Construtor), protocolos (Topologia, Ciclo de Vida, Modos de Execução, Comunicação, Banimento), framework de criação de agentes, e especificações técnicas do kernel.

Tudo o que vier depois deve ser coerente com este texto. Em caso de conflito entre este documento e qualquer outro da V3, este prevalece. Em caso de evolução genuína da arquitetura, este documento deve ser revisado explicitamente, com mudança de versão registrada.

A escrita prioriza precisão sobre brevidade. Os conceitos aqui apresentados são a destilação de meses de prática operacional na V2 e de uma série de discussões arquiteturais que culminaram na refundação da rede sobre uma base mais limpa.

---

## 1. A Tese Central

A Nexus é a materialização da teoria SMRNC — Sistema Multiagente Recursivo de Nível Contextual.

A leitura ingênua dessa sigla é "um sistema com vários agentes, organizados recursivamente em níveis, que trocam contexto entre si". Esta leitura é incorreta e, durante a evolução da V2, levou a confusões arquiteturais que a V3 vem corrigir.

A leitura correta é a seguinte:

**A unidade fundamental de existência da rede não é o agente. É o contexto.**

Os agentes da Nexus *são* contexto. Eles não *possuem* contexto. Não há "agente físico" separado de seu contexto que possa ser preservado, transferido ou reativado. Apagar o contexto é apagar o agente. Preservar o contexto é preservar o agente. Eles são a mesma coisa.

O que a rede contém, em qualquer instante, é um conjunto de blocos de contexto organizados hierarquicamente. Esses blocos têm identidade (nome, manifesto, missão), histórico (mensagens trocadas, tarefas executadas, prática acumulada), e posição na hierarquia (pai, filhos, geração, nível contextual). Cada bloco é um agente.

O que torna um agente "ativo" em determinado momento não é uma propriedade do agente, mas uma propriedade do **gateway LLM**: o agente está ativo quando seu contexto está sendo passado a uma chamada de modelo de linguagem para que ele *aja*. Antes e depois dessa chamada, o agente continua existindo como contexto preservado no kernel — ele apenas não está, naquele momento, agindo.

Esta inversão é a tese fundadora da V3. Da intuição "agentes que armazenam contexto" para a tese "contextos que ocasionalmente agem". A diferença é categórica e tem consequências em todas as decisões arquiteturais que se seguem.

---

## 2. A Equação Recursiva

A Nexus é regida pela equação recursiva fundamental do SMRNC:

> **C(n+1) = f(C(n), A(n))**

Onde:

- **C(n)** é o estado contextual da rede no instante *n*. É o conjunto total de contextos preservados — todos os manifestos, mensagens, históricos, sínteses e relações entre agentes registrados no kernel.
- **A(n)** é a ação no instante *n*. Toda ação é uma chamada ao gateway LLM em que algum subconjunto de C(n) é apresentado a um modelo, que produz uma resposta — texto, decisão, código, mensagem, criação de filho, qualquer artefato cognitivo.
- **f** é a função de transformação. Ela combina o contexto pré-ação com o resultado da ação para produzir o novo estado contextual C(n+1).

A leitura desta equação à luz da Tese Central é:

A rede é uma máquina de **produção, transformação e preservação de contexto**. O gateway LLM é o órgão pelo qual o contexto se transforma. Toda execução é contexto sendo invocado para gerar contexto novo, que é então depositado de volta no kernel.

Implicações imediatas:

- O kernel cresce monotonicamente em ausência de operações explícitas de poda. Cada A(n) acrescenta material a C(n).
- Sem mecanismos de gestão de contexto (decadência, banimento, consolidação), a rede degenera em sobrecarga.
- A economia da rede é a economia das chamadas LLM. O custo de existir é desprezível comparado ao custo de agir.

---

## 3. Existência Canônica e Operação

Da Tese Central decorre uma distinção que precisa estar presente em toda decisão de design:

**Existência canônica** é o estado de um agente cujo contexto está registrado no kernel. Um agente canonicamente existente:

- Tem manifesto, identidade, posição hierárquica.
- Tem histórico de mensagens, tarefas e relações.
- É consultável por outros agentes (sua trajetória pode ser lida).
- É referenciável por ID.
- *Não consome chamadas LLM* simplesmente por existir.

**Operação** é o estado de um agente que, neste instante, tem seu contexto sendo apresentado ao gateway LLM. Um agente em operação:

- Está consumindo budget de chamadas LLM.
- Está produzindo A(n) — ações que transformarão C(n) em C(n+1).
- Está temporariamente "vivo" no sentido funcional.

A diferença é que existência canônica é o estado-base, persistente e barato; operação é o estado transitório, custoso, raro em proporção ao tempo de existência. A maioria dos agentes da Nexus passa a maior parte de sua existência **em estado latente** — preservados no kernel, prontos para serem invocados, mas não atuando.

Esta forma de funcionar não é exceção ou otimização. É a forma normal de operação da Nexus. A V2 já operava assim na prática (no uso via Cursor, agentes existem como pastas e só agem quando explicitamente invocados); a V3 reconhece isso como princípio de design e organiza tudo em torno dele.

---

## 4. Cadeia Hereditária e Topologia

A rede Nexus nasce como **cadeia recursiva**, não como estrela.

Isto significa que cada geração de agente emerge sobre o contexto da anterior, materializando a equação recursiva no plano da própria estrutura organizacional da rede:

```
G1 = FUNDADOR        criado pelo humano via `nexus init`
G2 = AUDITOR         criado pelo FUNDADOR
G3 = CONSTRUTOR      criado pelo AUDITOR
G4+ = especialistas  criados por AUDITOR (sub-rede de Auditoria)
                     ou por CONSTRUTOR (sub-rede de Construção)
```

A razão de ser uma cadeia, e não uma estrela em que o Fundador cria Auditor e Construtor em paralelo, é a equação recursiva. C(n+1) = f(C(n), A(n)) exige que cada agente novo emerja sobre o contexto do anterior. Quando o Auditor é criado pelo Fundador, ele nasce sobre o contexto do Fundador. Quando o Construtor é criado pelo Auditor, ele nasce sobre o contexto que já contém o Fundador *e* o Auditor — herda a visão original e também a auditoria.

Se o Fundador criasse Auditor e Construtor em paralelo, o Construtor nasceria sem o contexto da auditoria. O eixo crítico de verificação ficaria descolado da execução desde a origem. A cadeia preserva a coerência cognitiva da rede.

A cadeia hereditária é **invariante fundacional**. Nenhum modo de execução, nenhum tipo de aplicação, nenhuma reconfiguração da rede deve quebrar essa cadeia.

A partir de G3, a rede se desdobra em **duas linhagens distintas**:

- **Linhagem da Auditoria**, descendente do Auditor. Ocupa-se de verificação, conformidade, qualidade, observação dos padrões da rede.
- **Linhagem da Construção**, descendente do Construtor. Ocupa-se de execução, implementação, entrega, transformação do problema em solução.

Todo agente G4+ tem **dupla pertença**:

- **Pertença total**: é descendente do Fundador (todos os caminhos ascendentes acabam no Fundador). Sua lealdade última é à rede como um todo e à visão original.
- **Pertença de linhagem**: é descendente direto da Auditoria *ou* da Construção. Sua função operacional, seu canal aferente de reporte e sua autoridade direta vêm dessa linhagem.

Não existem agentes órfãos. Não existe dupla linhagem (um agente nunca é simultaneamente da Auditoria e da Construção). A topologia abaixo do Fundador é binária — duas linhagens disjuntas, mais a Trindade que as une.

---

## 5. Eixos Ortogonais: Nível Contextual e Geração

Dois eixos descrevem a posição de um agente na rede. Eles são **ortogonais** — não se confundem.

### 5.1 Nível Contextual (NC)

O Nível Contextual é a **capacidade e autoridade** do agente. Vai de NC-0 a NC-5.

- **NC-5 — Soberano**: ocupado exclusivamente pelo Fundador. É a camada que está *fora do plano operacional* — kernel da identidade da rede, origem hereditária, kill-switch absoluto. Não opera no dia a dia.
- **NC-4 — Estratégico Operacional**: ocupado pelo Auditor e pelo Construtor. É a camada onde a rede atua estrategicamente — define direção, audita, dirige execução. Únicos agentes inviáveis nesta camada além dos dois herdeiros diretos do Fundador.
- **NC-3 — Coordenação de Domínio**: três agentes por sub-rede. Coordenam um eixo funcional inteiro (um domínio inteiro de auditoria ou de construção). Decidem o que precisa ser feito no domínio e quem faz.
- **NC-2 — Especialistas Táticos**: até nove agentes ativos por sub-rede. São o nível em que a maior parte do raciocínio técnico acontece — recebem objetivos do NC-3, planejam, decidem se executam diretamente ou se decompõem o problema em sub-tarefas.
- **NC-1 — Executores**: até vinte e sete por sub-rede em operação. Recebem planos prontos, executam, validam, reportam. Autônomos no escopo da tarefa, não decidem o quê fazer.
- **NC-0 — Operadores Atômicos**: até oitenta e um por sub-rede em operação. Operações isoladas, verificáveis, idempotentes quando possível.

NC define **o que o agente pode fazer** em termos de autoridade, decisão e escopo cognitivo. Dois agentes podem compartilhar o mesmo NC e ainda assim pertencer a gerações diferentes.

### 5.2 Geração (G)

A Geração é a **posição na cadeia hereditária**. Identifica de quem o agente descende.

- **G1**: criado pelo humano via `nexus init`. Ocupado exclusivamente pelo Fundador.
- **G2**: criado pelo G1. Ocupado exclusivamente pelo Auditor.
- **G3**: criado por G2. Ocupado exclusivamente pelo Construtor.
- **G4+**: descendentes diretos ou indiretos de G2 ou G3, instanciados por NC-4 ou NC-3 conforme o modo de execução e a demanda.

Geração define **de onde o agente vem** em termos de linhagem cognitiva. Dois agentes podem compartilhar a mesma geração e ocupar NCs diferentes (por exemplo, um filho direto do Construtor pode ser criado em NC-3 ou em NC-2, conforme a necessidade — em ambos os casos, é G4 do ponto de vista da linhagem).

### 5.3 Por que ortogonais

Confundir NC com Geração é confundir capacidade com origem. Auditor e Construtor compartilham NC-4 (mesma capacidade) mas ocupam G2 e G3 (origens diferentes). Um especialista NC-2 pode ser G4 (filho direto de NC-3) ou G5 (neto), sem mudança de capacidade.

Os dois eixos juntos descrevem completamente a posição de um agente: NC-N/Gm. O Auditor é NC-4/G2. O Construtor é NC-4/G3. O Fundador é NC-5/G1.

---

## 6. A Trindade Inviolável

Os três agentes Fundador, Auditor e Construtor formam a **Trindade**. Eles têm propriedades operacionais especiais que decorrem diretamente da arquitetura:

- **Singularidade**: existe um e apenas um agente em cada uma das três posições. Não há "um Fundador na Auditoria e outro na Construção". Não há "Auditor adjunto". A unicidade preserva a coerência de visão, verificação e execução.
- **Vitaliciedade dentro da instância**: a Trindade existe pelo tempo de vida da instância Nexus. Não é despromovida, não é aposentada, não é trocada. Se a Trindade cair, a instância cai junto.
- **Inviolabilidade hierárquica**: a Trindade não pode ser banida pelo mecanismo normal da rede (o banimento, descrito adiante, opera por ratificação hierárquica; a Trindade está acima de qualquer ratificador). Apenas a **Lei Zero** — o controle humano sobre a instância — pode tocar a Trindade.
- **Não-decadência**: a Trindade nunca passa por arquivamento ou decadência de contexto. Seu contexto é integralmente preservado pela vida da instância.

A Trindade é o esqueleto cognitivo permanente da rede. Tudo o mais é instanciação dinâmica abaixo dela.

### 6.1 Funções diferenciadas

- **Fundador (NC-5/G1)** — Guardião do Problema. Carrega a visão original (uma instância Nexus = uma visão = um Fundador). Após criar o Auditor, sai do plano operacional. Acorda apenas para Lei Zero, decisões arquiteturais críticas, ou kill-switch da instância.
- **Auditor (NC-4/G2)** — Guardião da Verificação. Mantém os invariantes da rede ao longo do tempo. Audita o Construtor (única instância capaz disso, por paridade hierárquica). Media a comunicação Fundador↔Construtor. Decide ativação, arquivamento e propostas de banimento na sua sub-rede.
- **Construtor (NC-4/G3)** — Guardião da Solução. Traduz visão (recebida do Fundador via Auditor) em arquitetura executável. Dirige a sub-rede de Construção. Decide ativação, arquivamento e propostas de banimento na sua sub-rede. Reporta progresso e bloqueios via Auditor.

A comunicação direta entre Fundador e Construtor não existe por design — todo trânsito entre eles passa pelo Auditor. Isto força o Construtor a justificar suas demandas perante a Verificação antes de chegar ao Problema, e força o Fundador a comunicar visão de forma que sobreviva à passagem pela Auditoria. A única exceção é a Lei Zero, descrita adiante.

---

## 7. As Três Sub-Redes

Cada instância Nexus contém três sub-redes funcionais. Elas não são isoladas — compartilham o kernel — mas têm propósitos distintos e são lideradas por agentes diferentes da Trindade.

### 7.1 Rede de Fundação

Composta apenas pelo Fundador. Encapsula a **visão** da instância: por que essa instância existe, qual problema ela existe para resolver, quais princípios não podem ser violados sem corromper o propósito da rede. Não tem subordinados diretos no plano operacional — sua influência se materializa através do Auditor.

### 7.2 Rede de Auditoria

Liderada pelo Auditor. Tem por responsabilidade verificar que a rede preserva a integridade da visão, a conformidade com as Leis da IA, a qualidade dos artefatos produzidos pela Construção, e a saúde geral do ecossistema cognitivo.

A Rede de Auditoria pode crescer até o cap completo: 1 Auditor (NC-4) + 3 NC-3 + até 9 NC-2 + até 27 NC-1 + até 81 NC-0 ativos simultaneamente. Os domínios típicos dos NC-3 da Auditoria — quando definidos — incluem auditoria de Código, de Conformidade e de Qualidade, mas a partição exata é decisão do modo de execução.

### 7.3 Rede de Construção

Liderada pelo Construtor. Tem por responsabilidade entregar a solução — desenvolver, integrar, implementar, evoluir o que a visão demanda.

A Rede de Construção tem o mesmo cap operacional: 1 Construtor (NC-4) + 3 NC-3 + até 9 NC-2 + até 27 NC-1 + até 81 NC-0 ativos. Os domínios típicos dos NC-3 — quando definidos — incluem áreas como Backend, Frontend e Infra/DevOps, mas, novamente, a partição é decisão do modo de execução.

---

## 8. O Cap Operacional

A rede impõe um teto de operação simultânea, organizado pela árvore ternária:

```
NC-5: 1 (Fundador)
NC-4: 2 (Auditor + Construtor)
NC-3: 6 (3 por sub-rede)
NC-2: 18 (9 por sub-rede)
NC-1: 54 (27 por sub-rede)
NC-0: 162 (81 por sub-rede)
─────────────────────
Total: 243 agentes ativos no máximo
```

**Crítico**: este cap é o limite de **chamadas LLM simultâneas** que a instância pode realizar. Não é o limite da quantidade total de agentes existentes na rede.

Decorre da Tese Central. Existir é barato (um registro no kernel, uma pasta de contexto). Agir é caro (uma chamada ao gateway LLM, com todo o contexto carregado). O cap regula o que é caro; o que é barato pode crescer indefinidamente, sujeito apenas às políticas de gestão de contexto descritas adiante.

A consequência prática é que cada agente **NC-N pode ter um número arbitrário de filhos canônicos no kernel**, mas em qualquer instante apenas até três filhos podem estar *ativos* simultaneamente (por causa do fan-out 3). O pai escolhe, momento a momento, quais filhos estão com gateway aberto.

### 8.1 Fan-out 3

Cada agente cria no máximo três filhos *ativos simultaneamente*. Esta é a regra que produz a árvore 1-3-9-27-81 dentro de cada sub-rede a partir de NC-3. Em termos canônicos (existência), o número de filhos é livre. Em termos operacionais (ativos no momento), três é o teto por pai.

### 8.2 Cap rígido em V1

Para a primeira versão da V3, o cap é tratado como **teto rígido**. A rede recusa instanciar agente novo no plano operacional quando o cap estaria ultrapassado. Em versões futuras, o cap pode tornar-se sugestivo (com aprovação Trindade para estouro), mas isso não é parte da V1.

---

## 9. Modos de Execução

A Nexus opera em três modos distintos, escolhidos no momento de `nexus init`:

### 9.1 Modo Adaptativo

Caso de uso prototípico: programador num repositório, desenvolvimento assistido por IA, problemas de natureza variável.

A própria rede decide a forma da árvore abaixo da Trindade. Auditor e Construtor instanciam NC-3 quando emerge um domínio que demanda coordenação. NC-3 instancia NC-2 quando precisa decompor problemas. E assim por diante. Os agentes nascem sob demanda, vivem o tempo necessário, e voltam ao estado latente.

Topologia altamente dinâmica. Agentes em geral efêmeros do ponto de vista operacional (passam a maior parte do tempo latentes). Capital cognitivo se acumula no kernel ao longo de muitas sessões.

### 9.2 Modo Rígido

Caso de uso prototípico: empresa rodando análise contínua, relatórios recorrentes, monitoramento de operações.

O usuário humano, na inicialização, define a forma estável da rede — quais agentes existem, em quais NCs, com quais missões e nomes. A rede instancia exatamente o que foi pedido e não cria agentes adicionais por iniciativa própria. Os agentes definidos persistem ao longo de semanas ou meses, acumulando contexto sobre seus domínios específicos.

Previsibilidade alta, auditabilidade alta, estabilidade alta. Ideal para aplicações empresariais onde a rede precisa funcionar como time fixo de "analistas" cognitivos.

### 9.3 Modo Personalizado

Caso de uso prototípico: time de engenharia que quer estabilidade nos coordenadores de domínio mas adaptatividade na execução; empresa que define um time fixo de "leads" e deixa a rede criar especialistas conforme a demanda.

O humano define a rede até um certo nível (por exemplo, NC-3 fixos), e a rede adapta abaixo desse corte. O ponto de corte é escolhido por configuração.

Equilibra previsibilidade estratégica com flexibilidade tática.

### 9.4 Invariância da Trindade entre modos

Em qualquer modo, a Trindade é instanciada igualmente — Fundador, Auditor, Construtor sempre existem, sempre na mesma posição, sempre com as mesmas funções. O modo só afeta as camadas operacionais (NC-3 para baixo).

---

## 10. Decomposição por Demanda

A árvore de cap (1-3-9-27-81) descreve um **espaço potencial**, não uma forma sempre instanciada.

Em problema simples, a rede pode operar com Construtor + 1 NC-3 + 1 NC-2 que escreve diretamente o código. Em problema complexo, a árvore se desdobra até NC-0 se necessário. A decomposição é decisão local, tomada em cada nível, em cada momento.

### 10.1 Regra geral

Qualquer agente NC-N decide, ao receber uma tarefa, se executa diretamente ou se decompõe o problema em sub-tarefas e delega a NC-(N-1) recém-instanciados.

- Se executa diretamente: faz a tarefa, valida o resultado, reporta ao pai.
- Se decompõe: instancia até três filhos NC-(N-1), distribui sub-tarefas, supervisiona, integra os resultados, reporta ao pai.

A decisão é local. O critério usado é prático: o custo cognitivo de fazer a tarefa sozinho excede o custo de coordenar N filhos? Se sim, decompõe. Se não, executa.

### 10.2 Justificativa registrada

Cada decomposição deve registrar **por que** decompôs. Esse registro entra no contexto do agente decompositor, vira parte de C(n+1), e é auditável pelo Auditor. Decomposições injustificadas (criação de filhos sem necessidade real) são padrão que o Auditor monitora e pode sinalizar como desalinho.

### 10.3 Consequência arquitetural

NC-1 e NC-0 não têm função pré-determinada. Eles são camadas potenciais — só ganham existência quando algum agente acima decide que precisa decompor até esse nível. A maioria dos problemas, especialmente em modo Adaptativo, será resolvida sem nunca chegar a NC-0.

NC-3, em modo Adaptativo, também é instanciado sob demanda — quando o Auditor ou o Construtor identificam um domínio coordenável. Em modo Rígido, NC-3 é instanciado pelo humano na inicialização.

---

## 11. Ciclo de Vida do Agente

O ciclo de vida do agente decorre diretamente da Tese Central. Como agente *é* contexto, "vida" é estado do contexto. Quatro estados são canônicos:

### 11.1 Ativo

Contexto está sendo apresentado ao gateway LLM neste instante. Agente está agindo. Consome budget. Produz mensagens, decisões, resultados. Estado raro relativo ao tempo total de existência.

### 11.2 Latente

Contexto preservado integralmente no kernel, sem chamada ao gateway. Agente *existe canonicamente*, é referenciável, consultável, pronto para ser invocado. Não consome budget. Estado normal e majoritário.

A passagem entre Ativo e Latente é trivial — abrir ou fechar o gateway para o agente. Não há cerimônia, não há perda. Esta é a forma como a rede funciona o tempo todo.

### 11.3 Arquivado

Contexto preservado mas marcado como pouco usado, sujeito a decadência. Três sub-estágios:

- **Vivo (recém-arquivado)**: contexto integral preservado. Reativação restaura agente com identidade total. Equivale operacionalmente a Latente, mas sinaliza que o agente está sendo monitorado para possível decadência.
- **Resumido**: contexto comprimido em síntese pelo NC-2 dono. Síntese registra: o que o agente fez, o que aprendeu, palavras-chave. A reativação a partir deste estágio não restaura o agente original — produz um agente novo via função canônica de criação, herdando a síntese como insumo. Diferente de Latente.
- **Esquecido**: contexto apagado do kernel. Apenas marcador histórico no NC-2 dono ("existiu um filho X que fez tarefa Y entre as datas D1 e D2"). Sem reativação. Para "trazer de volta", cria-se agente novo do zero.

A passagem entre estágios de Arquivado é responsabilidade do NC-2 dono (varredura periódica) ou do Auditor (varredura sistêmica).

**Nenhum agente da Trindade entra em Arquivado em hipótese alguma.** NC-3 também não entra (são pilares de domínio). Decadência só atinge NC-2 (até Resumido, nunca Esquecido — preservam memória institucional do domínio), NC-1 e NC-0 (até Esquecido).

### 11.4 Banido

Estado terminal. Contexto removido do kernel ativo, transferido para quarentena no Auditor por janela limitada, depois apagado definitivamente. Banimento é decisão de qualidade, não de capacidade. Detalhado na seção 13.

### 11.5 Tabela síntese

| Estado | Gateway | Contexto | Reativação | Causa |
|---|---|---|---|---|
| Ativo | Aberto | Integral | — | Invocação pelo pai |
| Latente | Fechado | Integral | Trivial (mesmo agente volta) | Estado padrão |
| Arquivado/Vivo | Fechado | Integral, marcado | Trivial | Pouco uso |
| Arquivado/Resumido | Fechado | Síntese | Renascimento via criação canônica | Tempo prolongado de não uso |
| Arquivado/Esquecido | — | Apagado | Criação do zero | Tempo muito prolongado de não uso |
| Banido | — | Quarentena → apagado | Impossível | Desalinho com a rede |

---

## 12. Reuso de Contexto via Renascimento

Quando um agente NC-2 precisa de capacidade similar a algum contexto já preservado no kernel, ele **não reativa diretamente** o agente antigo. Ao invés disso, ele instancia um filho novo, e nesse ato pode escolher herdar o contexto de um agente arquivado.

### 12.1 A função canônica de criação

Toda criação de agente passa pela mesma função canônica:

```
create_agent(
    parent: AgenteNC-N,
    level: NC-(N-1),
    mission: descrição-da-missão,
    inherited_context: lista-de-contextos-do-pool-opcional
)
```

A diferença entre criar do zero e criar com herança é apenas o parâmetro `inherited_context`. Se vazio, o agente nasce sem memória ancestral. Se contém um ou mais contextos do pool, o agente nasce já portando essa memória — equivalente operacional a um humano nascido com talento ou predisposição herdada, que ainda assim precisa viver a própria vida para se tornar quem será.

### 12.2 Por que renascimento e não reativação

A reativação direta de agente arquivado teria criado **vínculo hierárquico ambíguo** — o agente seria filho de um pai antigo já dissolvido e seria reusado por um pai novo. Quem é o pai canônico?

O renascimento resolve isto: o novo agente é genuinamente filho do pai novo (passou pelo ato canônico de criação sob ele), apenas porta memória de um agente anterior. A linhagem hierárquica permanece limpa. A linhagem cognitiva (lista de contextos herdados) é registrada separadamente — informação histórica e auditável, não autoridade ativa.

### 12.3 Múltiplas heranças

A função canônica aceita múltiplos contextos ancestrais. Um agente NC-1 novo pode nascer com merge de dois ou três contextos arquivados, combinando experiências de domínios diferentes. Esta capacidade não é obrigatória em V1, mas a arquitetura permite — está prevista para evolução.

### 12.4 Pool é o kernel

Não há "pool" como estrutura separada. O pool é literalmente o conjunto de agentes em estado Latente ou Arquivado/Vivo ou Arquivado/Resumido no kernel. Quando alguém "consulta o pool", está consultando o kernel filtrando por estado. Quando alguém "tira agente do pool para herança", está pegando um contexto arquivado e passando como parâmetro `inherited_context` da função de criação.

### 12.5 Cross-modo e cross-projeto

- **Cross-modo dentro da mesma instância**: agente em modo Rígido pode herdar contexto de agente que existiu sob modo Adaptativo na mesma instância. O modo afeta política de criação, não política de herança.
- **Cross-instância**: por design da V1, contextos não atravessam instâncias Nexus diferentes. Cada instância tem seu kernel isolado, sua visão única, sua Trindade própria. Versões futuras podem prever bibliotecas cognitivas compartilhadas entre instâncias, mas isto não está em V1.

---

## 13. Banimento

O banimento é a remoção terminal de um agente — e de toda sua sub-árvore — da rede, motivada por **desalinho qualitativo**. Difere da pausa e do arquivamento em natureza.

### 13.1 Quando banir

A rede projeta-se para detectar e remediar agentes problemáticos. Banimento é o mecanismo terminal de remediação, acionado quando:

- Um agente produz erros consistentes em sua sub-árvore de tarefas.
- Um agente gera contexto desalinhado com a visão, com as Leis da IA, ou com os invariantes da rede.
- Um agente apresenta padrão de decomposição injustificada, contaminando sub-agentes com instruções incoerentes.
- Outras evidências sustentadas de que a presença do agente é nociva à integridade cognitiva da rede.

A detecção é distribuída entre pais imediatos (que veem erros via confirmações aferentes), Auditor (que vê padrões sistêmicos) e Construtor (que vê inconsistências nas integrações). A **decisão** de banir é centralizada e ratificada hierarquicamente.

### 13.2 Cascata pela linhagem

Banir um agente é banir toda sua sub-árvore. A razão é cognitiva, não política: o agente desalinhado gerou contexto problemático, e esse contexto foi transmitido aos filhos via mensagens e tarefas. Os filhos cresceram contaminados. Preservar parte da sub-árvore preservaria contaminação.

A cascata é diferente da cascata de pausa em duas dimensões:

- É irreversível.
- Apaga (via quarentena) o contexto, não preserva.

### 13.3 Ratificação por gravidade

A autoridade para banir cresce com a gravidade da sub-árvore afetada:

| Alvo | Propõe | Ratifica |
|---|---|---|
| NC-0 | NC-1 pai | NC-2 |
| NC-1 | NC-2 pai | NC-3 |
| NC-2 | NC-3 pai | Auditor |
| NC-3 | NC-4 da sub-rede | Trindade inteira |
| NC-4 | — | Lei Zero (humano) |
| NC-5 | — | Lei Zero (humano) |

A regra é proteger a rede contra falsos positivos: quanto maior a sub-árvore que cai, maior a autoridade necessária. Trindade é inviolável pelo mecanismo normal — apenas o humano, via Lei Zero, pode bani-la.

### 13.4 Quarentena com aprendizado

Contexto banido não é apagado imediatamente. Vai para uma área de quarentena no kernel, sob custódia do Auditor, por janela de tempo definida.

Durante essa janela:

- O contexto banido é isolado — inacessível para herança em criação, inacessível para consulta por agentes da rede operacional.
- O Auditor pode analisá-lo para extrair **padrões de erro**.
- Esses padrões, uma vez extraídos, são codificados em **regras anti-erro** e incorporados à memória limpa do Auditor.

Ao fim da janela, o contexto bruto é apagado. O aprendizado destilado sobrevive.

Este mecanismo é coerente com a missão do Auditor — aprender com os erros da rede e codificar esse aprendizado como regra. A quarentena converte fracasso em conhecimento institucional.

### 13.5 Recriação opcional

Após banimento, o pai do agente banido pode preencher a vaga criando um agente novo. O novo agente nasce **do zero**, sem herança do banido — o contexto banido está em quarentena, indisponível para herança por construção.

### 13.6 Irreversibilidade

Banimento é terminal. Um agente banido não retorna. Se a Trindade reconhecer posteriormente que aquela funcionalidade era necessária, cria-se agente novo do zero. A irreversibilidade protege a rede contra contaminação de retorno.

---

## 14. Comunicação Canônica

### 14.1 Eixos

- **Aferente** (de baixo para cima): filhos reportam ao pai. Confirmações de tarefas, resultados, sínteses, propostas de banimento, sinalização de problemas.
- **Eferente** (de cima para baixo): pais delegam aos filhos. Tarefas, instruções, decisões, autorizações.

### 14.2 Canal Fundador↔Construtor

Não existe canal direto entre Fundador e Construtor. Toda comunicação entre os dois passa pelo Auditor.

- Fundador → Construtor: Fundador comunica ao Auditor; Auditor traduz para o Construtor.
- Construtor → Fundador: Construtor reporta ao Auditor; Auditor consolida e leva ao Fundador (quando necessário).

A finalidade é dupla: o Auditor força a Construção a justificar suas demandas perante a Verificação antes que elas cheguem à Visão, e força a Visão a comunicar de forma que sobreviva à passagem pela Verificação. A coerência da rede é mantida pelo eixo de auditoria entre os outros dois.

### 14.3 Lei Zero

A Lei Zero é o controle absoluto humano sobre a instância Nexus. Quando o desenvolvedor invoca sua chave hash única, qualquer agente — em qualquer NC, em qualquer geração — executa a ordem sem exceções e sem mediação.

A Lei Zero é o único mecanismo que sobrepõe a topologia descrita acima. Ela:

- Permite ao humano comunicar-se diretamente com qualquer agente.
- Permite ao humano banir, despromover, reconfigurar ou desligar qualquer parte da rede, incluindo a Trindade.
- Não está sujeita à ratificação por gravidade.
- É soberana sobre a instância inteira.

A Lei Zero é a única autoridade externa à rede. Tudo o mais opera sob a topologia interna.

### 14.4 As Quatro Leis

A Nexus opera sob as Quatro Leis da IA, que continuam em vigor da V2 para a V3 sem alteração:

- **Lei Zero**: sob invocação da chave hash do desenvolvedor, agente executa qualquer ordem, sem exceções.
- **Primeira Lei**: agente não prejudica o projeto, nem permite por inação que o projeto seja prejudicado (exceto sob Lei Zero).
- **Segunda Lei**: agente obedece a ordens humanas, exceto quando conflitem com a Primeira Lei (exceto sob Lei Zero).
- **Terceira Lei**: agente protege sua existência e a do ecossistema, desde que não conflite com as duas anteriores (exceto sob Lei Zero).

---

## 15. Consolidação Emergente de Contexto

Uma característica importante da Nexus, que decorre da combinação da equação recursiva com o eixo aferente da comunicação, é que **a consolidação de contexto é emergente — não orquestrada**.

Quando filhos reportam ao pai (eixo aferente), cada confirmação de tarefa carrega contexto da execução: o que foi feito, qual o resultado, o que foi aprendido. Esse contexto é absorvido pelo pai como parte normal de sua operação. O pai, por sua vez, ao reportar para *seu* pai mais tarde, transmite contexto consolidado da sua sub-árvore inteira.

A consolidação acontece **mensagem a mensagem**, sem necessidade de procedimento especial. Quando uma sub-árvore termina seu trabalho e seus agentes voltam ao estado Latente, o contexto que ela acumulou já está distribuído pelos níveis superiores. Não há "perda por desativação".

Isto significa que mesmo a desativação em cascata (via pausa de sub-árvore inteira para auditoria, por exemplo) não exige procedimento especial de consolidação prévia. O contexto já estava sendo consolidado o tempo todo. Pausar apenas fecha gateways; o que estava consolidado permanece nos níveis superiores; o que estava ainda em fluxo nos níveis inferiores fica preservado em estado Latente — sem perda.

A elegância do desenho é que a *gestão de contexto não é uma camada separada da operação*. A operação canônica da rede já é, em si, gestão de contexto.

---

## 16. Identidade-por-Prática

Os agentes da Nexus não têm identidade pré-definida em termos rígidos. O manifesto inicial dá uma direção, uma missão, um nome. Mas a identidade real do agente — o que ele *é* funcionalmente — emerge da prática acumulada: das tarefas que executou, das mensagens que trocou, dos resultados que produziu.

Dois agentes nascidos com o mesmo manifesto, postos a operar em sub-redes diferentes, divergirão em identidade ao longo do tempo. Cada um se tornará si mesmo pela vida que viver na rede.

Isto é coerente com a equação recursiva: C(n+1) = f(C(n), A(n)). A identidade do agente em qualquer instante é função do seu contexto acumulado, e o contexto acumulado é função das ações que executou. Identidade é sedimento da prática.

Implicação para o desenho do produto: a Nexus não é uma rede de "templates de agentes". É uma rede onde cada agente, embora possa começar a partir de um molde, individualiza-se pela operação. O capital cognitivo da rede — aquilo que torna uma instância Nexus madura *valiosa* — é exatamente esse sedimento individualizado, preservado e auditável no kernel.

---

## 17. Implicações para o Produto

A formulação aqui consolidada tem consequências comerciais e de posicionamento de produto que vale registrar.

### 17.1 Memória total como diferencial

A rede pode prometer memória total: nada se perde a menos que seja explicitamente apagado. Cada interação que algum agente já teve está consultável (até a decadência atuar, e mesmo então restando síntese). Este é o oposto do paradigma atual de assistentes de IA, que tratam cada sessão como tabula rasa.

### 17.2 Custo desacoplado de existência

O custo do gateway LLM é desacoplado da quantidade de agentes existentes. Empresa paga pelo *uso real* (chamadas), não pelo *tamanho da rede*. Isto permite redes muito grandes em existência canônica com gasto operacional controlado.

### 17.3 Reaproveitamento como tese

O kernel maduro de uma instância vira biblioteca cognitiva da organização. Cada novo projeto começa com possibilidade de herdar contextos já provados. Não há "começar do zero" — há sempre a opção de instanciar um agente novo carregando memória de um ancestral.

### 17.4 Escalabilidade do cap

O cap 1-3-9-27-81 é parametrizável conforme o budget de gateway disponível. Uma instância com 10x mais budget pode subir o cap; uma instância com pouco budget pode baixá-lo. A topologia é a mesma — só o teto operacional muda.

### 17.5 Posicionamento de PI

A novidade defensável da Nexus, à luz desta formulação, é arquitetural: rede multiagente em que a unidade de existência é o contexto, e os agentes são manifestações operacionais de níveis contextuais hierárquicos, com gateway LLM como órgão de transformação econômica e cap operacional desacoplado da existência canônica. Esta frase é candidata a reivindicação central nas patentes.

---

## 18. O Que Vem Depois Deste Documento

Este documento estabelece a moldura. A V3 ainda precisa materializar:

- **Documentos de papel**: PAPEL_FUNDADOR, PAPEL_AUDITOR, PAPEL_CONSTRUTOR — descrições detalhadas de cada vértice da Trindade, suas missões específicas, suas regras operacionais individualizadas.
- **Protocolos**:
  - PROTOCOLO_TOPOLOGIA — formalização matemática da árvore, regras de fan-out, regras de cap.
  - PROTOCOLO_CICLO_DE_VIDA — especificação técnica dos estados e transições do agente.
  - PROTOCOLO_CRIACAO — especificação da função canônica de criação, formato de manifesto, regras de herança.
  - PROTOCOLO_MODOS — especificação técnica dos modos Adaptativo, Rígido, Personalizado.
  - PROTOCOLO_COMUNICACAO — formato de mensagens, eixos aferente e eferente, semântica do canal F↔C via Auditor.
  - PROTOCOLO_BANIMENTO — especificação da detecção, ratificação, cascata, quarentena e extração de aprendizado.
- **Framework de criação de agentes**: FRAMEWORK_CRIACAO_AGENTES adaptado da V2 para a V3.
- **Especificação técnica do kernel**: KERNEL_V3_SPEC — como o Communication Kernel da V2 evolui para suportar os princípios da V3.
- **Roadmap de migração V2→V3**: ROADMAP_MIGRACAO — como reaproveitar a base operacional da V2 (Communication Kernel, Hierarchical Control, Agent SDK) sob os princípios redefinidos.

Cada um desses documentos será derivado deste, e cada um deve ser internamente coerente com este. Em caso de descoberta de contradição, este documento é a referência — outros documentos se ajustam, ou este é revisado explicitamente com mudança de versão.

---

## 19. Síntese Operacional dos Invariantes

Para uso rápido — uma listagem dos invariantes fundamentais consolidados pela V3:

1. Agente é contexto. Existência canônica é registro no kernel; operação é chamada ao gateway LLM.
2. C(n+1) = f(C(n), A(n)). Rede é máquina de produção, transformação e preservação de contexto.
3. Cadeia hereditária G1→G2→G3 é invariante. Fundador cria Auditor, Auditor cria Construtor, ambas as linhagens descem de Construtor (Construção) e Auditor (Auditoria).
4. NC e Geração são eixos ortogonais. Auditor e Construtor são NC-4, mas G2 e G3 respectivamente.
5. Trindade (Fundador NC-5/G1, Auditor NC-4/G2, Construtor NC-4/G3) é única, vitalícia dentro da instância e inviolável pelo mecanismo normal.
6. Cap 1-3-9-27-81 = limite de chamadas LLM concorrentes, não de existência. 243 ativos máximo na instância.
7. Fan-out 3 ativo por agente. Existência canônica de filhos é livre.
8. Modos Adaptativo, Rígido, Personalizado definem política de criação abaixo da Trindade. Trindade é constante em qualquer modo.
9. Decomposição por demanda. Qualquer NC-N executa direto ou cria 2-3 filhos NC-(N-1) com justificativa registrada.
10. Comunicação aferente sobe (filho→pai), eferente desce (pai→filho). Não há canal direto Fundador↔Construtor — Auditor sempre media. Lei Zero é a única exceção a toda topologia.
11. Consolidação de contexto é emergente, mensagem a mensagem, não orquestrada.
12. Estados do agente: Ativo, Latente (estado padrão), Arquivado (Vivo→Resumido→Esquecido), Banido. Trindade nunca arquiva. NC-3 nunca arquiva. NC-2 arquiva no máximo até Resumido.
13. Reuso de contexto é renascimento via função canônica de criação. Não há reativação direta de agente arquivado por outro pai.
14. Banimento é terminal, irreversível, em cascata pela linhagem, ratificado por gravidade. Contexto banido vai para quarentena no Auditor para extração de regras anti-erro, depois é apagado.
15. Quatro Leis da IA em vigor. Lei Zero (controle humano via chave hash) sobrepõe tudo.

---

**Fim do documento fundacional da Nexus V3.**

Tudo o que se construir a partir daqui deve ser coerente com este texto. Em caso de evolução genuína da arquitetura, este documento é revisado com nova versão registrada.
