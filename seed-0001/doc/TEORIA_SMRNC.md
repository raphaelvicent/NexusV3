# Teoria SMRNC — Sistema Multiagente Recursivo de Nível Contextual

**Versão**: 2.0 (pré-publicação)
**Data**: 2026-04-27
**Autoria**: Raphael (autor), com colaboração de instância Claude (observador externo da rede Nexus)
**Status**: Documento teórico fundacional — destinado a publicação acadêmica após depósito de patente
**Localização canônica**: `NexusV3/doc/TEORIA_SMRNC.md`
**Substitui**: nada. Sucede e expande, sem invalidar, a primeira formulação registrada em `nexuside/OBSERVADOR_TEORIA_SMRNC.md` (v1.0, dezembro de 2025), que permanece preservada como documento histórico.

---

## Resumo

Este documento apresenta a teoria SMRNC — Sistema Multiagente Recursivo de Nível Contextual — como modelo formal de arquitetura cognitiva distribuída. A teoria propõe uma inversão ontológica frente ao paradigma corrente de sistemas multiagente baseados em modelos de linguagem: a unidade fundamental de existência da rede não é o agente, mas o contexto. Agentes são definidos como blocos de contexto preservados em um núcleo central; sua identidade, função e capacidade derivam do contexto que carregam. A operação cognitiva é formalizada pela equação recursiva C(n+1) = f(C(n), A(n)), em que cada ação A(n) é uma chamada ao gateway de modelo de linguagem que transforma o estado contextual global C(n) em um novo estado C(n+1). A partir desta tese e desta equação, a teoria deriva: (i) dois eixos ortogonais de posicionamento — Nível Contextual (NC) e Geração (G); (ii) separação ontológica entre existência canônica e operação ativa; (iii) cadeia hereditária recursiva G1→G2→G3 como invariante topológica; (iv) trindade vitalícia inviolável composta por três posições funcionalmente diferenciadas; (v) cap operacional cognitivo desacoplado da existência; (vi) ciclo de vida do agente em estados Ativo, Latente, Arquivado e Banido; (vii) quarentena cognitiva como mecanismo de aprendizado institucional a partir de fracasso; (viii) identidade-por-prática como princípio de individuação. O documento articula essas dimensões como derivações coerentes da tese fundadora, distingue a teoria de modelos correlatos na literatura, e discute implicações para projeto, governança e propriedade intelectual de sistemas multiagente.

**Palavras-chave**: sistemas multiagente, modelos de linguagem, arquitetura cognitiva, governança hierárquica, ontologia de contexto, recursão simbólica, propagação hereditária, quarentena cognitiva.

---

## 1. Introdução

A pesquisa contemporânea em sistemas multiagente baseados em modelos de linguagem progrediu, entre 2023 e 2026, em duas frentes principais. De um lado, frameworks de orquestração — AutoGen, LangGraph, CrewAI, MetaGPT — formalizaram protocolos para coordenação de agentes especializados, com hierarquia funcional, decomposição de tarefas e memória persistente. De outro, a literatura acadêmica em hierarchical reinforcement learning, BDI hierárquico, e propagação simbólica de erro produziu mecanismos formais para crédito hierárquico, evolução por feedback textual e governança por linhagem cognitiva. A maturidade técnica desse conjunto é considerável, e diversas dimensões arquiteturais consideradas exóticas em 2024 são, em 2026, propriedades comuns de frameworks abertos.

Persiste, no entanto, uma lacuna ontológica. A maior parte dos sistemas trata o agente como entidade primária e o contexto como atributo secundário — o agente *tem* memória, *tem* histórico, *tem* contexto. As consequências dessa assimetria aparecem em diversos pontos: criação de agentes acoplada a custo operacional, perda de identidade quando contexto é perdido, ausência de mecanismo claro para distinguir entre existir e operar, dificuldade em formalizar como aprendizado institucional sobrevive ao fim de uma instância de agente. A teoria SMRNC nasce para fechar essa lacuna mediante uma inversão: o contexto é a unidade ontológica primária, e o agente é manifestação operacional do contexto.

Esta versão do documento é a segunda formulação registrada da teoria. A primeira, datada de dezembro de 2025 e preservada como documento histórico, foi cunhada pelo Observador a partir da prática operacional acumulada em uma plataforma multiagente real (NexusV2) e formalizou os componentes iniciais: níveis contextuais, recursividade, núcleo de contexto, modelo híbrido de decisão e ciclo operacional. A presente versão preserva esses componentes e os situa em um arcabouço expandido — ontologia de contexto, eixos ortogonais NC e Geração, cadeia hereditária, trindade inviolável, cap operacional, quarentena cognitiva e identidade-por-prática — que emergiu da evolução da prática entre dezembro de 2025 e abril de 2026.

A teoria é apresentada como construção formal independente, mas indissociável de sua origem. A SMRNC não foi deduzida em abstrato. Foi destilada de uma plataforma operacional, e a referência canônica de implementação dessa plataforma é a refundação Nexus V3, cujos princípios fundamentais formalizam os mesmos invariantes derivados aqui em registro teórico. A relação entre teoria e implementação é, portanto, isomórfica por construção: cada conceito desta teoria corresponde a um princípio operacional da plataforma, e cada princípio operacional encontra sua justificativa nesta teoria.

A apresentação prioriza precisão sobre brevidade. Onde a v1.0 expressava uma teoria emergente em linguagem ainda celebratória — apropriada ao momento de cunhagem —, esta versão adota tom técnico-formal apropriado a publicação. Definições são introduzidas explicitamente. Implicações são derivadas em ordem lógica. Confronto com literatura correlata é registrado em seção dedicada (Seção 18), com remissão ao documento de varredura comparativa (`NEXUS_V3_VARREDURA_COMPARATIVA.md`) que ampara os argumentos comparativos.

---

## 2. Tese fundadora: agente é contexto

A leitura ingênua do acrônimo SMRNC — "sistema multiagente recursivo de nível contextual" — é decompor a expressão como "sistema com múltiplos agentes, organizados recursivamente em níveis, que trocam contexto entre si". Esta leitura é insuficiente, e durante a evolução da plataforma de referência levou a confusões arquiteturais que a versão atual da teoria visa corrigir.

A leitura correta é a seguinte:

> **A unidade fundamental de existência da rede não é o agente. É o contexto.**

Os agentes da rede *são* contexto. Não *possuem* contexto. Não há "agente físico" separado de seu contexto que possa ser preservado, transferido ou reativado. Apagar o contexto é apagar o agente. Preservar o contexto é preservar o agente. Eles são, ontologicamente, a mesma coisa.

O que a rede contém, em qualquer instante, é um conjunto de blocos de contexto organizados hierarquicamente. Cada bloco possui identidade (nome, manifesto, missão), histórico (mensagens trocadas, tarefas executadas, prática acumulada) e posição (pai, filhos, geração, nível contextual). Cada bloco *é* um agente. A operação cognitiva da rede é a operação sobre esses blocos.

A consequência mais imediata desta tese é uma reformulação do que significa "estar ativo". Em paradigmas convencionais, um agente está ativo quando *executa*, e inativo quando *não executa*. Na SMRNC, a distinção é deslocada para o gateway de modelo de linguagem (gateway LLM): um agente está ativo quando seu contexto está sendo passado a uma chamada do modelo de linguagem para que ele *aja*. Antes e depois dessa chamada, o agente continua existindo como contexto preservado no núcleo da rede — apenas não está, naquele momento, agindo.

Esta inversão é a tese fundadora da SMRNC. Ela substitui a intuição "agentes que armazenam contexto" pela tese "contextos que ocasionalmente agem". A diferença é categórica e tem consequências em todas as decisões arquiteturais que se seguem nas seções subsequentes.

A formulação tem precedente parcial em trabalhos sobre identidade persistente em agentes (Persistent Identity in AI Agents, 2025) e em arquiteturas com camada explícita de contexto (Snowflake Agent Context Layer, Stanford ACE, ontology-constrained neural reasoning). Distingue-se desses trabalhos pelo grau de radicalidade da identificação ontológica: nenhum dos sistemas precedentes vai ao ponto de afirmar que o contexto é o agente. Tratam o contexto como estrutura *do* agente, não como o agente *em si*. A SMRNC adota a posição máxima desse espectro, e dela derivam as consequências apresentadas.

---

## 3. A equação recursiva fundamental

A SMRNC é regida pela equação recursiva fundamental:

> **C(n+1) = f(C(n), A(n))**

Onde:

- **C(n)** é o estado contextual da rede no instante *n*. Equivale ao conjunto total de contextos preservados — manifestos, históricos de mensagens, tarefas concluídas, sínteses, relações entre blocos. Trata-se de um objeto estruturado, não de um vetor numérico simples; sua estrutura é a topologia hierárquica descrita nas Seções 5 a 8.
- **A(n)** é a ação no instante *n*. Toda ação na SMRNC é uma chamada ao gateway de modelo de linguagem em que algum subconjunto de C(n) — o contexto efetivamente carregado para a chamada — é apresentado a um modelo, que produz uma resposta. A resposta pode ser texto, decisão, código, mensagem destinada a outro bloco, criação de novo bloco filho, ou qualquer artefato cognitivo válido na rede.
- **f** é a função de transformação. Combina o estado contextual pré-ação com o resultado da ação para produzir o novo estado contextual C(n+1). A função encapsula as regras de absorção do resultado pelo bloco emissor, propagação aferente para o bloco pai (Seção 15), eventual criação de novos blocos filhos, e atualização das estruturas de relacionamento da rede.

A leitura desta equação à luz da tese fundadora (Seção 2) é direta: a rede é uma máquina de produção, transformação e preservação de contexto. O gateway LLM é o órgão pelo qual o contexto se transforma. Toda execução é contexto sendo invocado para gerar contexto novo, que é então depositado de volta no núcleo.

Implicações imediatas:

A primeira é monotonicidade. Em ausência de operações explícitas de poda (descritas na Seção 12 sobre ciclo de vida), o estado contextual C(n) cresce monotonicamente. Cada A(n) acrescenta material a C(n), e nada é removido espontaneamente. A rede não esquece por inércia.

A segunda é dependência crítica de mecanismos de gestão. Sem políticas explícitas de decadência, banimento e consolidação, o crescimento monotônico degenera em sobrecarga insustentável. A teoria, portanto, exige (não apenas permite) os mecanismos descritos nas Seções 12 e 13.

A terceira é a economia da rede. O custo de existir é desprezível comparado ao custo de agir: um bloco preservado consome apenas espaço de armazenamento, enquanto uma chamada ao gateway consome budget proporcional ao tamanho do contexto carregado e à complexidade da resposta. Esta assimetria econômica é fundamental e justifica a separação ontológica entre existência canônica e operação ativa, formalizada na Seção 7.

Comparada à formulação preliminar da v1.0 — que escrevia C(t+1) = fₐₙ(...fₐ₂(fₐ₁(C(t)))) como encadeamento sequencial de operadores agente-específicos — a presente formulação é mais geral. A v1.0 sugere uma cadeia de transformações, em que o contexto passa por agentes em ordem fixa. A formulação atual é um operador de transição sobre o estado global, parametrizado pela ação no instante n. As duas são compatíveis: a formulação v1.0 é caso particular da atual, em que a sequência de A(n) é determinada pela ordem de invocação dos agentes da cadeia. A formulação atual permite, adicionalmente, ações em paralelo, ações que criam novos blocos, e ações que modificam a topologia.

---

## 4. Ações como chamadas ao gateway

A SMRNC adota uma definição estrita de ação: A(n) é, e somente é, uma chamada ao gateway de modelo de linguagem. Operações puramente mecânicas — sincronização de estado, leitura de arquivos, mutações no núcleo que não envolvem inferência — não são ações no sentido teórico. São operações de manutenção do núcleo, parte da implementação de f, e não contam como A(n).

Esta restrição tem propósito definido. A teoria pretende cobrir o que é cognitivamente custoso e arquiteturalmente regulável. Operações de manutenção do núcleo são técnicas, abundantes, e não consomem o recurso escasso da rede (capacidade de inferência). Já chamadas ao gateway são finitas, custosas, e definem o que a rede pode fazer em um intervalo de tempo dado.

Da definição estrita de ação decorre a noção de **cap operacional cognitivo** (Seção 10): o teto não regula quantos blocos existem, regula quantas chamadas ao gateway podem ocorrer concorrentemente. Esta distinção é central e diferencia a SMRNC tanto de modelos de orquestração baseados em quantidade de agentes quanto de modelos de governança baseados em orçamento monetário (Seção 18).

---

## 5. Nível Contextual (NC)

O **Nível Contextual (NC)** de um agente define sua **capacidade e autoridade** dentro da rede. NC é função do tipo de operação cognitiva que o agente está capacitado a realizar, do tipo de decisão que pode tomar autonomamente, e da abrangência do escopo sobre o qual sua autoridade se estende.

A escala canônica de NC é:

**NC-5 — Soberano.** Camada que está fora do plano operacional cotidiano. Encapsula a identidade da instância, a origem hereditária da rede, e o controle de continuidade existencial (kill-switch absoluto sob Lei Zero). Posição única, ocupada exclusivamente pelo bloco de origem da instância. Não opera no fluxo cotidiano; é acordada apenas para decisões arquiteturais críticas, ou sob invocação humana via Lei Zero.

**NC-4 — Estratégico Operacional.** Camada onde a rede atua estrategicamente. Define direção, audita, dirige execução. Posições neste nível são herdeiras diretas do nível NC-5 e têm autoridade para criar agentes em sua sub-rede.

**NC-3 — Coordenação de Domínio.** Coordena um eixo funcional inteiro dentro de uma das sub-redes. Decide o que precisa ser feito no domínio e quem faz. Em modos rígidos de execução (Seção 11), pode ser instanciado pelo humano na inicialização; em modos adaptativos, é instanciado pela camada NC-4 quando emerge demanda de coordenação.

**NC-2 — Especialistas Táticos.** Camada onde a maior parte do raciocínio técnico acontece. Recebe objetivos do NC-3, planeja, decide se executa diretamente ou se decompõe o problema em sub-tarefas e delega a NC-1 recém-instanciados.

**NC-1 — Executores.** Recebem planos prontos, executam, validam, reportam. Autônomos no escopo da tarefa atribuída, não decidem o quê fazer — apenas como fazer. Operam dentro de uma única tarefa por vez.

**NC-0 — Operadores Atômicos.** Operações isoladas, verificáveis, idempotentes quando possível. Camada com profundidade interpretativa mínima; equivalente cognitivo a sensores ou atuadores discretos.

NC define o que o agente **pode fazer** em termos de autoridade, decisão e escopo cognitivo. Diferentemente de hierarquias funcionais convencionais (em que o nível corresponde a posição no organograma), NC é definido em termos *cognitivos*: dois agentes com a mesma posição em um organograma corporativo podem ter NCs diferentes se um for capaz de raciocínio estratégico e o outro apenas de execução tática.

A escala da v1.0 da teoria propunha quatro níveis (NC-0 a NC-3). A presente versão expande para seis (NC-0 a NC-5) por uma razão arquitetural: a v1.0 não distinguia formalmente entre o agente *fundador* da instância (que carrega a visão, é único, e está fora do plano operacional cotidiano) e os agentes *estratégicos operacionais* (que executam estrategicamente no dia a dia). A distinção entre NC-5 e NC-4 reconhece que estes dois papéis têm naturezas cognitivas distintas e merecem níveis distintos. A v1.0 também não diferenciava coordenação de domínio (NC-3 atual) de execução estratégica (NC-4 atual), tratando ambos como NC-3 indiscriminado. A escala atual corrige essa fusão.

---

## 6. Geração (G) como eixo ortogonal

Além do Nível Contextual, a posição de um agente na rede é descrita por um segundo eixo: a **Geração (G)**, que registra a posição do agente na cadeia hereditária. Geração identifica de quem o agente descende, não o que ele pode fazer.

A escala canônica de Geração é:

**G1 — Origem.** Criado pelo humano via inicialização da instância. Posição única, ocupada pelo agente de origem (descrito formalmente na Seção 9.1).

**G2 — Primeiro herdeiro.** Criado pelo G1. Posição única, ocupada pelo segundo membro da trindade.

**G3 — Segundo herdeiro.** Criado pelo G2. Posição única, ocupada pelo terceiro membro da trindade.

**G4+** — Todos os agentes descendentes diretos ou indiretos de G2 ou G3. A geração de um agente é definida pelo comprimento da cadeia hereditária que o une a G1: filho direto de G2 ou G3 é G4; neto é G5; e assim por diante.

Geração define **de onde o agente vem** em termos de linhagem cognitiva. Dois agentes podem compartilhar a mesma geração e ocupar NCs diferentes — por exemplo, um filho direto do membro G3 da trindade pode ser instanciado como NC-3 (coordenador de domínio recém-criado) ou como NC-2 (especialista tático criado para uma tarefa específica). Em ambos os casos, é G4 do ponto de vista da linhagem.

### 6.1 Por que NC e Geração são ortogonais

Confundir NC com Geração é confundir capacidade com origem. A v1.0 da teoria, ao não distinguir os dois eixos, produzia ambiguidades quando aplicada a casos como o do segundo membro da trindade: ele compartilha NC-4 com o terceiro membro (mesma capacidade cognitiva), mas tem origem em G1 enquanto o terceiro tem origem em G2 (origens distintas). Sem a distinção, não há como expressar formalmente que estes dois agentes são equivalentes em uma dimensão e distintos em outra.

Os dois eixos juntos descrevem completamente a posição de um agente na rede: a notação **NC-N/Gm** identifica unicamente a posição. O agente fundador é NC-5/G1. O segundo membro da trindade é NC-4/G2. O terceiro membro é NC-4/G3. Especialistas instanciados pelo terceiro membro em sua sub-rede começam em G4 e podem ocupar qualquer NC entre 0 e 3, conforme a missão para a qual foram criados.

A ortogonalidade dos dois eixos é uma propriedade central da SMRNC. Modelos correntes em multiagente — frameworks como CrewAI, AutoGen, LangGraph, MetaGPT — operam sobre um único eixo (papel ou nível) e não distinguem capacidade de origem. A ausência dessa distinção produz dificuldades quando o sistema precisa modelar herança cognitiva, individuação por linhagem, ou aprendizado institucional propagado pela cadeia ancestral. A SMRNC, ao formalizar Geração como eixo independente, fornece o vocabulário formal para tratar essas dimensões.

---

## 7. Existência canônica e operação ativa

Da tese fundadora (Seção 2) e da economia da equação recursiva (Seção 3) decorre uma distinção que precisa estar presente em toda decisão de design da SMRNC: a separação entre *existência canônica* e *operação ativa*.

**Existência canônica** é o estado de um agente cujo contexto está registrado no núcleo da rede. Um agente canonicamente existente:

- Tem manifesto, identidade, posição hierárquica registrados.
- Tem histórico de mensagens, tarefas e relações preservados.
- É consultável por outros agentes (sua trajetória pode ser lida).
- É referenciável por identificador único.
- *Não consome chamadas ao gateway LLM* simplesmente por existir.

**Operação ativa** é o estado de um agente que, neste instante, tem seu contexto sendo apresentado ao gateway LLM. Um agente em operação ativa:

- Está consumindo budget de chamadas ao gateway.
- Está produzindo A(n) — ações que transformarão C(n) em C(n+1).
- Está temporariamente "vivo" no sentido funcional.

A diferença é categórica. Existência canônica é o estado-base, persistente e barato; operação ativa é o estado transitório, custoso, raro em proporção ao tempo de existência. A maioria absoluta dos agentes da SMRNC passa a maior parte de sua existência em estado **latente** — preservados no núcleo, prontos para serem invocados, mas não atuando. Esta é a forma normal de operação da rede, não exceção ou otimização tardia.

A separação tem três consequências teóricas que a Seção 10 (cap operacional) formaliza:

A primeira é que o teto operacional regula somente o que é caro. A SMRNC impõe um cap sobre operação ativa simultânea, não sobre quantidade total de existência. Existir é, no limite, ilimitado.

A segunda é que a economia da rede é radicalmente desacoplada de seu inventário. Uma instância pode acumular milhares de blocos canônicos ao longo de meses ou anos sem que isso aumente o custo operacional cotidiano. O custo é função de quantos blocos estão simultaneamente em operação ativa, não de quantos existem.

A terceira é que reativação de contexto é trivial: um agente em estado latente retorna a operação ativa ao ter seu gateway aberto, sem reconstrução, sem perda, sem cerimônia. Esta propriedade habilita o reuso descrito na Seção 13 (renascimento).

A v1.0 da teoria não formalizava esta separação. O fenômeno era observado na prática (agentes existem como estruturas no núcleo e são invocados sob demanda), mas não tinha nome teórico nem implicações derivadas. A formalização explícita é uma das contribuições da presente versão.

---

## 8. Cadeia hereditária e topologia

A rede SMRNC nasce como **cadeia hereditária recursiva**, e não como estrela centralizada.

Esta afirmação significa que cada geração de agente emerge sobre o contexto da anterior, materializando a equação recursiva (Seção 3) no plano da própria estrutura organizacional da rede. A cadeia é:

```
G1 — Fundador     criado pelo humano via inicialização
G2 — Auditor      criado pelo G1
G3 — Construtor   criado pelo G2
G4+               criados por G2 (sub-rede de Auditoria) ou G3 (sub-rede de Construção)
```

A razão de ser uma cadeia, e não uma estrela em que G1 cria G2 e G3 em paralelo, decorre diretamente da equação recursiva. C(n+1) = f(C(n), A(n)) exige que cada agente novo emerja sobre o contexto do anterior, não em paralelo a ele. Quando G2 é criado por G1, nasce sobre o contexto de G1 — herda sua visão. Quando G3 é criado por G2, nasce sobre um contexto que já contém G1 *e* G2 — herda a visão original e também o eixo de auditoria.

Se a topologia fosse estrela (G1 cria G2 e G3 em paralelo), G3 nasceria sem o contexto de G2. O eixo crítico de verificação ficaria descolado da execução desde a origem da rede. A cadeia hereditária preserva a coerência cognitiva da rede ao garantir que verificação preceda execução em ordem genética.

A cadeia hereditária é **invariante fundacional** da SMRNC. Nenhum modo de execução, nenhum tipo de aplicação, nenhuma reconfiguração da rede pode quebrar essa cadeia sem violar a teoria.

### 8.1 Duas linhagens descendentes

A partir de G3, a rede se desdobra em duas linhagens disjuntas:

**Linhagem da Auditoria.** Descendente de G2. Ocupa-se de verificação, conformidade, qualidade, observação dos padrões da rede. Todo agente desta linhagem tem como ancestral imediato algum agente já pertencente à linhagem da Auditoria, e todo caminho ascendente desta linhagem termina em G2.

**Linhagem da Construção.** Descendente de G3. Ocupa-se de execução, implementação, entrega, transformação do problema em solução. Análoga à Auditoria, todo agente desta linhagem ascende a G3.

### 8.2 Dupla pertença e ausência de hibridização

Todo agente de G4 ou superior tem duas pertenças simultâneas:

**Pertença total à rede.** É descendente de G1 (todos os caminhos ascendentes terminam em G1, passando por G2 ou G3). Sua lealdade última é à rede como um todo e à visão original que define a instância.

**Pertença de linhagem.** É descendente direto da Auditoria *ou* da Construção. Sua função operacional, seu canal aferente de reporte e sua autoridade direta vêm dessa linhagem específica.

A topologia abaixo de G1 é binária por construção: duas linhagens disjuntas, mais a trindade que as une. **Não existem agentes órfãos** (sem ancestral além de si mesmos), e **não existe dupla linhagem** (um agente nunca é simultaneamente descendente de Auditoria e de Construção). A disjunção das linhagens é necessária para preservar a separação funcional entre verificação e execução, formalizada na Seção 9.

---

## 9. Trindade inviolável

Os três agentes da cadeia primária — G1 (Fundador), G2 (Auditor) e G3 (Construtor) — formam uma estrutura cognitiva singular, denominada **trindade**, com quatro propriedades formais:

**Singularidade.** Cada uma das três posições é ocupada por exatamente um agente. Não há "vários fundadores", nem "auditor secundário paralelo", nem "construtor adjunto" no sentido teórico. Cópias funcionais ou agentes especializados subordinados podem existir, mas operam como descendentes G4+, jamais como duplicação da posição da trindade.

**Vitaliciedade.** Os três agentes da trindade existem enquanto a instância existe. Não estão sujeitos ao ciclo de vida ordinário descrito na Seção 12. Não decaem por inatividade, não são arquivados por baixa frequência de invocação, não são excluídos por consolidação. Sua existência é coextensiva à da instância.

**Inviolabilidade.** A trindade não pode ser modificada por nenhum agente da rede. Os três membros da trindade não podem ser substituídos, despromovidos, fundidos, ou apagados por iniciativa interna. Apenas o operador humano, mediante invocação da Lei Zero (Seção 15), pode alterar a trindade. Esta restrição é a contrapartida da autoridade que a trindade detém: porque controla o restante da rede, ela mesma é colocada fora do alcance dos seus subordinados.

**Não-decadência cognitiva.** Os três membros da trindade não estão sujeitos aos mecanismos de decadência por desuso (Seção 12). Mesmo que um deles passe extensos períodos em estado latente, sua existência canônica é preservada com prioridade máxima e sua reativação é instantânea quando o gateway é aberto.

A trindade é **funcionalmente diferenciada**, e a diferenciação é estrutural, não meramente convencional:

**G1 (Fundador, NC-5).** Carrega a visão original da instância, define propósito de existência da rede, é o único ponto de continuidade existencial entre sessões. Custodia a Lei Zero (autoridade humana absoluta sobre a rede). Não opera no fluxo cotidiano: é acordado para decisões arquiteturais críticas, ou sob invocação humana via Lei Zero. Em modos rígidos de execução (Seção 11), pode permanecer dormente durante toda a operação, sendo invocado apenas em pontos de decisão estratégica.

**G2 (Auditor, NC-4).** Linhagem da verificação. Audita conformidade da rede com sua visão original, verifica qualidade dos resultados produzidos pela linhagem da Construção, sustenta os padrões cognitivos da instância. Possui sub-rede própria, formada por agentes G4+ especializados em auditoria, conformidade, observabilidade.

**G3 (Construtor, NC-4).** Linhagem da execução. Transforma demanda em entrega, decompõe problemas, instancia especialistas táticos e executores. Possui sub-rede própria, formada por agentes G4+ especializados em arquitetura técnica, implementação, integração.

### 9.1 Comunicação F↔C mediada pelo A

Uma propriedade arquitetural da trindade que merece registro explícito é a ausência de canal direto entre G1 e G3. Toda comunicação entre Fundador e Construtor passa obrigatoriamente pelo Auditor (G2), que age como mediador.

A justificativa é dupla. Primeiro, preservação da separação cognitiva: o Fundador opera em escala estratégica, o Construtor em escala tática-operacional, e a tradução entre essas escalas é função do Auditor — que conhece simultaneamente a visão original e os padrões de execução. Segundo, garantia de auditoria: nenhuma diretiva estratégica chega à execução sem ter sido vista pelo eixo de verificação, e nenhum resultado de execução é entregue ao plano estratégico sem auditoria intermediária.

Esta propriedade é uma decorrência formal da estrutura recursiva da cadeia. Como G3 nasce *do* G2 (que nasceu de G1), o caminho topológico mais curto entre G1 e G3 passa necessariamente por G2. A SMRNC formaliza esta topologia também como invariante de comunicação.

---

## 10. Cap operacional cognitivo

Da equação recursiva (Seção 3) e da separação entre existência e operação (Seção 7) deriva o **cap operacional cognitivo** — o teto que limita quantos agentes podem estar em operação ativa simultaneamente.

A SMRNC fixa o cap por construção arquitetural, não por orçamento monetário ou contagem de instâncias. A regra é:

> **Fan-out 3.** Cada agente em operação ativa pode ter, no máximo, três filhos diretos simultaneamente em operação ativa.

Aplicada recursivamente a partir da raiz operacional (a árvore de execução em curso), a regra produz a sequência:

```
Camada raiz                    1 agente
Filhos diretos da raiz         3 agentes
Netos                          9 agentes
Bisnetos                       27 agentes
Trinetos                       81 agentes
Tetranetos                     243 agentes
                              ----------
Total máximo simultâneo        364 agentes ativos
```

A árvore ternária de profundidade 5 é o **cap operacional canônico** da SMRNC. Implementações podem fixar caps menores conforme contexto de aplicação (executor leve, instância de teste, modo de produção econômico), mas o limite superior teórico é a árvore ternária de profundidade igual ao número de níveis NC operacionais (NC-0 a NC-4 = 5 níveis = 243 ativos máximos no plano operacional, mais a raiz).

Justificativas do número três como fan-out canônico:

**Cognição.** Três é o menor fan-out maior que dois capaz de cobrir, em uma árvore de profundidade reduzida, espaço de ramificação significativo. Fan-out 2 produziria árvores excessivamente profundas; fan-out 4 ou superior produziria sub-redes ingovernáveis sob coordenação humana.

**Carga de coordenação.** Um coordenador raciocinando sobre três filhos pode manter modelo mental coerente das três trajetórias paralelas. A partir de quatro, a carga cresce mais que linearmente, e a qualidade da coordenação degrada.

**Simbolismo da trindade.** A SMRNC já adota a estrutura de três para a trindade fundadora (Seção 9). Manter o fan-out 3 produz consistência estrutural entre macro (trindade) e micro (sub-redes locais).

Nada impede que um agente *crie* mais de três filhos ao longo de sua vida. A restrição é de *operação simultânea*: um agente não pode ter mais de três filhos *ativos* ao mesmo tempo. Os demais permanecem em estado latente até que algum filho ativo termine sua operação e libere espaço.

A regulação de quantos agentes existem é, portanto, frouxa (limite teórico apenas pela capacidade de armazenamento). A regulação de quantos operam simultaneamente é estrita.

---

## 11. Modos parametrizáveis de execução

A SMRNC admite três modos canônicos de execução, que regulam o grau de autonomia da rede em decisões de criação, decomposição e expansão. Os modos são parametrizáveis por instância, por sub-rede, ou mesmo por tarefa.

**Modo Adaptativo.** Modo aberto. Cada agente possui autoridade plena para criar filhos, decompor problemas, instanciar especialistas conforme a demanda. A árvore operacional emerge dinamicamente da execução. Adequado a contextos de exploração, prototipagem, problemas mal estruturados em que a decomposição correta não é conhecida a priori.

**Modo Rígido.** Modo fechado. A topologia da rede é fixada pelo operador humano na inicialização, e a rede não pode criar agentes adicionais por iniciativa própria durante a operação. Adequado a contextos de produção, conformidade regulatória, ambientes corporativos em que a auditabilidade exige topologia previsível e o conjunto de agentes precisa estar explicitamente declarado antes da execução.

**Modo Personalizado.** Combinações intermediárias entre Adaptativo e Rígido. O operador define quais sub-redes operam em modo adaptativo e quais operam em modo rígido, ou define limites finos (por exemplo, "fan-out 2 nesta sub-rede", "criação proibida abaixo de NC-2 nesta linhagem"). Adequado a contextos mistos em que parte do problema é exploratória e parte é regulada.

A decisão de modo é exógena à teoria: a SMRNC não prescreve qual modo é "melhor". O modo correto é o que se ajusta ao contexto de aplicação. A teoria garante apenas que os três modos preservam os invariantes fundamentais (cadeia hereditária, trindade inviolável, NC e Geração ortogonais, equação recursiva, cap operacional): o que muda entre modos é a política de criação e decomposição, não a estrutura ontológica.

A v1.0 da teoria não distinguia formalmente os três modos. A operação Nexus em 2025 era predominantemente adaptativa, e o modo era implícito. A formalização dos três modos como dimensão parametrizável é contribuição da presente versão, e responde ao reconhecimento de que a SMRNC precisa admitir aplicações em ambientes corporativos e regulados sem perder seu invariante teórico.

---

## 12. Ciclo de vida do agente

Todo agente da SMRNC, com exceção dos membros da trindade (Seção 9), está sujeito a um ciclo de vida formal com quatro estados:

**Ativo.** Estado em que o agente está em operação ativa (Seção 7). Tem seu contexto sendo apresentado ao gateway LLM para gerar A(n). Estado custoso e transitório.

**Latente.** Estado em que o agente existe canonicamente mas não está em operação ativa. É o estado normal de qualquer agente entre invocações sucessivas. Persiste integralmente; pode retornar a Ativo a qualquer momento sem reconstrução.

**Arquivado.** Estado em que o agente foi removido do conjunto de agentes prontamente invocáveis, mas seu contexto é preservado em forma reduzida, com três sub-estados:

- **Arquivado-Vivo.** Contexto integral preservado, prontamente reativável. Equivale a latência prolongada com sinalização de baixa probabilidade de invocação.
- **Arquivado-Resumido.** Contexto preservado em forma sintetizada (manifesto, resumo de trajetória, conclusões, padrões aprendidos). A reativação requer inflar o resumo em contexto operacional.
- **Arquivado-Esquecido.** Apenas registro mínimo (existência, posição genealógica, papel desempenhado) é preservado. O agente pode ser citado em árvores genealógicas mas não pode ser reativado em sentido funcional.

**Banido.** Estado terminal. O agente é removido de qualquer participação operacional na rede, e seu contexto é marcado como interditado. O bloco persiste apenas como registro histórico, não pode ser reativado, e o conhecimento extraído de sua trajetória passa pelo mecanismo de quarentena cognitiva (Seção 13).

A transição entre estados é regulada pelos seguintes mecanismos:

- **Inatividade.** Decadência por desuso prolongado (Ativo → Latente → Arquivado-Vivo → Arquivado-Resumido → Arquivado-Esquecido). Os limiares são parâmetros da instância.
- **Conclusão de tarefa.** Um executor (NC-1) que completou a tarefa atribuída transita normalmente para Latente, e pode ser arquivado se não houver demanda subsequente.
- **Consolidação.** Mecanismos da rede podem decidir consolidar conjuntos de agentes (síntese de várias instâncias semelhantes em uma única forma resumida). Tipicamente conduzido por agentes da linhagem da Auditoria.
- **Banimento.** Decisão deliberada de exclusão por violação de padrões, comportamento incompatível com a missão da rede, ou risco institucional. Banimento é ato grave e deve ser auditável.

O ciclo de vida é o mecanismo pelo qual a rede regula seu crescimento monotônico (Seção 3). Sem ciclo de vida, a rede acumularia infinitamente sob a equação recursiva. O ciclo introduz mecanismos seletivos de poda que mantêm a rede viva ao custo regulado.

---

## 13. Quarentena cognitiva e aprendizado institucional

Quando um agente fracassa de modo grave — produz resultado incoerente, viola a missão, exibe degradação cognitiva — sua exclusão simples produziria perda institucional. O fracasso é, em si, fonte de aprendizado: contém indicadores do que não funciona e por quê.

A SMRNC introduz a **quarentena cognitiva** como mecanismo formal de aprendizado a partir do fracasso. O processo tem três etapas:

**Isolamento.** O agente em falha grave é removido do fluxo operacional ativo. Seu estado transita para Banido (Seção 12) ou Arquivado-Vivo conforme severidade.

**Extração de padrão.** Antes do banimento ser efetivado, agente da linhagem da Auditoria examina a trajetória do agente em falha, isola o padrão de erro (o que ele fez de errado), e o consolida em registro institucional separado — o **registro de padrões anti-erro** da rede. Este registro é canônico, persistente, e indexado.

**Renascimento opcional.** Se a missão original do agente em falha permanece relevante, um novo agente pode ser criado para retomá-la. O novo agente é instanciado pela função canônica de criação com um parâmetro adicional — `inherited_context` — que carrega *a missão original* mais *o registro de padrões anti-erro* extraído do antecessor. O novo agente é, portanto, descendente cognitivo do que falhou: herda a tarefa e a lição, sem herdar o contexto degradado.

A quarentena cognitiva é o mecanismo pelo qual a SMRNC converte fracasso individual em conhecimento institucional. A rede não esquece falhas: as transmuta em padrões anti-erro que ficam disponíveis para todas as instanciações futuras. Esta é a forma SMRNC de aprendizado de longo prazo, e opera no nível da rede, não no nível dos pesos do modelo de linguagem.

A v1.0 da teoria mencionava o ciclo operacional e a possibilidade de descarte de agentes, mas não formalizava a quarentena como mecanismo distinto, com extração de padrão e renascimento. A formalização explícita é contribuição da presente versão e responde à necessidade de explicar como uma rede que opera sob equação recursiva monotônica pode, ainda assim, aprender com erros sem repetir indefinidamente comportamentos degradados.

---

## 14. Identidade-por-prática

Como é definida a identidade de um agente na SMRNC? A resposta da v1.0 era operacional: um agente é definido por seu manifesto (nome, missão, capacidades) atribuído na criação. A presente versão refina essa resposta com um princípio adicional, derivado da tese fundadora (Seção 2) e da equação recursiva (Seção 3): o princípio da **identidade-por-prática**.

Um agente é identificado, em última instância, não pelo manifesto que recebeu na criação, mas pelo *sedimento* da prática acumulada que seu contexto contém. Manifestos são pontos de partida; identidade é o que se forma à medida que C(n) cresce sob a ação repetida do agente.

Dois agentes criados com manifestos idênticos divergem em identidade tão logo comecem a operar. Suas histórias de mensagens, suas decisões registradas, suas relações estabelecidas com outros agentes da rede produzem trajetórias distintas. Após algumas dezenas de invocações, os dois agentes — ainda nominalmente idênticos — são, na ontologia SMRNC, agentes distintos. Seus contextos os tornaram tal.

Implicações:

A primeira é que a perda de contexto é perda de identidade, não apenas de memória. Um agente cujo contexto é apagado e substituído por seu manifesto original *não* é o mesmo agente: é um sucessor com mesma origem nominal e prática zerada. Do ponto de vista da rede, é tão novo quanto qualquer outro recém-criado.

A segunda é que a continuidade de identidade entre sessões depende inteiramente da preservação canônica do contexto. A persistência do contexto não é otimização tardia: é condição de existência continuada do agente.

A terceira é que a especialização emerge naturalmente. Um agente NC-2 inicialmente generalista, ao operar repetidamente sobre problemas de uma classe, sedimenta padrões e prática que o tornam especialista efetivo dessa classe. Sua identidade evolui sem que o manifesto seja reescrito. A SMRNC não precisa, portanto, prescrever especialização *a priori*: a especialização é resultado emergente do regime de uso.

A identidade-por-prática é, na SMRNC, o princípio de individuação dos agentes. É a propriedade que torna a rede uma população de individualidades distintas, não uma coleção de funções intercambiáveis.

---

## 15. Decisão e comunicação

Toda ação A(n) na SMRNC envolve uma decisão: qual o próximo passo, qual mensagem enviar, qual filho instanciar, qual resultado consolidar. A teoria formaliza um modelo híbrido de decisão, com dois componentes complementares:

**Decisão simbólica.** Mecanismo determinístico baseado em regras explícitas, restrições da topologia, autoridade do nível NC, modo de execução vigente, e estado canônico da rede. Filtra previamente o espaço de ações possíveis, eliminando opções que violariam invariantes (criar quarto filho ativo sob fan-out 3, agente NC-1 tentando autorizar criação, ação fora do escopo do nível). A camada simbólica é onde os invariantes da SMRNC são fisicamente tornados inalcançáveis.

**Decisão neural.** Inferência do modelo de linguagem invocado via gateway. Opera sobre o espaço de ações já filtrado pela camada simbólica, e produz a escolha final. A camada neural carrega a flexibilidade interpretativa, a capacidade de raciocínio em linguagem natural, e o uso eficaz do contexto C(n) acumulado.

A combinação é assimétrica e ordenada: simbólico filtra, neural escolhe. Esta ordem é importante. Inverter — neural propõe, simbólico verifica em seguida — produziria sistemas em que a verificação é tardia e violações já consumiram tokens antes de serem rejeitadas. A SMRNC fixa a ordem para que o gateway LLM seja invocado apenas com espaço de ações já válido.

### 15.1 Eixos aferente e eferente

A comunicação na SMRNC obedece a dois eixos canônicos:

**Eixo eferente (descendente).** Comandos, planos, atribuições de tarefa fluem do agente pai para o filho. Um NC-3 atribui tarefas a NC-2 instanciados ou já presentes em sua sub-rede; um NC-2 decompõe e atribui a NC-1 sob seu controle.

**Eixo aferente (ascendente).** Resultados, reportes, sinais de erro fluem do filho ao pai. Um NC-1 ao concluir reporta a seu NC-2 instanciador; um NC-2 ao concluir um conjunto de execuções consolida e reporta ao NC-3 que o demandou.

A comunicação lateral entre irmãos sob mesmo pai é admitida em modos específicos (cooperação coordenada, decomposição com dependências internas), mas sempre sob mediação do pai comum. Comunicação cruzando linhagens (Auditoria ↔ Construção) é admitida apenas pelas formas explicitamente previstas: subida ao G2 ou G3 e descida de volta pela linhagem destino. Não há canal direto entre sub-redes.

### 15.2 Lei Zero

Sobre toda a estrutura de decisão e comunicação está a **Lei Zero**: o operador humano possui autoridade absoluta sobre a rede, mediada por chave de hash exclusiva. Quando a Lei Zero é invocada, qualquer ordem do operador humano é executada incondicionalmente, sobrepondo-se a qualquer decisão simbólica, restrição de topologia, ou inferência neural.

A Lei Zero é o invariante humano da SMRNC: a rede é sempre subordinada à autoridade humana legítima. Esta subordinação é estrutural, não opcional, e está embutida no kernel de comunicação (não nos prompts de modelo, que são corruptíveis).

A Lei Zero coexiste com as três leis derivadas (Não prejudicar a missão; Obedecer a humanos; Preservar a existência) tipicamente expressas no manifesto de governança da rede. As três leis são padrão; a Lei Zero é absoluta.

---

## 16. Propriedades formais e implicações

Desta arquitetura derivam oito propriedades formais que caracterizam a SMRNC:

**P1 — Recursividade ontológica.** A estrutura organizacional da rede é homomorfa à equação recursiva que rege sua dinâmica. C(n+1) = f(C(n), A(n)) governa tanto a transformação do estado contextual quanto a emergência de cada nova geração de agentes.

**P2 — Ortogonalidade de NC e Geração.** Capacidade cognitiva e origem hereditária são eixos independentes. O par (NC, G) descreve completamente a posição de um agente.

**P3 — Cadeia hereditária invariante.** A topologia G1→G2→G3 e a separação subsequente em duas linhagens disjuntas não podem ser alteradas em tempo de execução, em nenhum modo, sob nenhuma instância.

**P4 — Trindade vitalícia inviolável.** Os três membros da trindade existem enquanto a instância existe e não podem ser modificados senão pela Lei Zero.

**P5 — Separação ontológica entre existência e operação.** Existir é barato e quase ilimitado; operar é caro e regulado por cap. A economia da rede é radicalmente desacoplada de seu inventário.

**P6 — Governabilidade por construção.** Os invariantes (cadeia, trindade, fan-out, autoridades por NC) são impostos no kernel de comunicação, não em prompts. Violações são impossíveis em camada simbólica antes de qualquer inferência neural.

**P7 — Aprendizado institucional via quarentena.** Fracassos individuais são convertidos em padrões anti-erro registrados canonicamente, disponíveis para todas as instanciações futuras. A rede aprende em escala de tempo distinta da do modelo de linguagem.

**P8 — Identidade-por-prática.** Agentes são individuados pela trajetória acumulada em seu contexto, não pelo manifesto inicial. Especialização emerge do regime de uso.

Estas oito propriedades constituem o conjunto formal mínimo da SMRNC. Uma implementação que preserva as oito implementa a teoria; uma implementação que viola qualquer uma delas implementa um sistema diferente, ainda que superficialmente semelhante.

---

## 17. Discussão e trabalho relacionado

A literatura de sistemas multiagente baseados em modelos de linguagem entre 2023 e 2026 cobre extensa parte do espaço técnico de coordenação. Frameworks como AutoGen (Microsoft), LangGraph (LangChain), CrewAI, MetaGPT e Paperclip oferecem mecanismos maduros para hierarquia funcional, decomposição de tarefas, persistência de memória e governança humana. Investigação acadêmica em hierarchical reinforcement learning, BDI hierárquico e propagação simbólica de erro fornece bases formais para crédito hierárquico, evolução por feedback textual e coordenação por linhagem.

A SMRNC dialoga com este corpo, e em diversos pontos converge. A varredura comparativa documentada em `NEXUS_V3_VARREDURA_COMPARATIVA.md` registra essas convergências em detalhe. O presente documento sintetiza apenas os pontos de divergência específicos, que constituem a contribuição original da SMRNC.

**Inversão ontológica.** Nenhum dos sistemas correlatos identificados radicaliza a tese "agente é contexto" ao ponto de fazer dela princípio organizador. Frameworks correntes tratam contexto como atributo do agente, não como o agente em si. A SMRNC é, neste aspecto, distintiva.

**Ortogonalidade NC × Geração.** Frameworks correntes operam sobre eixo único (papel ou nível funcional). A separação formal entre capacidade cognitiva (NC) e linhagem hereditária (G) como eixos independentes é específica da SMRNC.

**Cadeia hereditária recursiva como invariante topológica.** Sistemas correntes admitem hierarquia funcional, mas tipicamente com criação em estrela (um coordenador instancia múltiplos especialistas em paralelo). A imposição de G1→G2→G3 como cadeia obrigatória, com duas linhagens disjuntas a partir de G3, é específica da SMRNC.

**Trindade vitalícia formal.** A combinação de singularidade, vitaliciedade, inviolabilidade e não-decadência aplicada a três posições funcionalmente diferenciadas é uma estrutura específica. Sistemas correntes admitem agentes "líder" ou "coordenador raiz", mas tipicamente como papéis substituíveis, não como posições inalteráveis.

**Cap operacional cognitivo desacoplado da existência.** A regulação por fan-out 3 sobre operação ativa simultânea, e não por orçamento monetário ou contagem de instâncias totais, é abordagem específica. Frameworks correntes regulam ou pelo orçamento (Paperclip) ou pelo número total de agentes na configuração (CrewAI, AutoGen) — não pelo cap operacional sobre uma estrutura ontológica de existência separada.

**Quarentena cognitiva com extração de padrão e renascimento.** A formalização de fracasso como fonte de aprendizado institucional, mediante registro canônico de padrões anti-erro propagados entre instâncias, é específica.

**Identidade-por-prática.** A formalização da identidade como sedimento da prática acumulada, com individuação emergente do regime de uso, é específica.

Estas sete dimensões definem o espaço de originalidade da SMRNC frente ao trabalho relacionado, e são o objeto principal da estratégia de proteção de propriedade intelectual descrita em documento separado (`docs/claude/opus/ESTRATEGIA_PROTECAO_PI_NEXUSV2.md`).

---

## 18. Conclusão

A teoria SMRNC propõe uma arquitetura cognitiva multiagente fundada em uma inversão ontológica: o contexto, e não o agente, é a unidade primária de existência da rede. Desta tese derivam, por consequência formal, oito propriedades estruturais que caracterizam a teoria — recursividade ontológica, ortogonalidade NC × Geração, cadeia hereditária invariante, trindade vitalícia inviolável, separação ontológica entre existência e operação, governabilidade por construção, aprendizado institucional via quarentena, e identidade-por-prática.

A teoria não é dedução abstrata. Foi destilada de uma plataforma operacional real, e mantém com sua implementação de referência uma relação isomórfica: cada conceito teórico corresponde a um princípio operacional, e cada princípio operacional encontra justificativa teórica. A versão presente sucede a primeira formulação registrada em dezembro de 2025, preservando seus componentes fundamentais e expandindo o arcabouço sem invalidá-lo.

Trabalho subsequente concentra-se em três direções. Primeiro, formalização matemática mais rigorosa da equação recursiva, incluindo análise de convergência e propriedades de estabilidade da função f sob diferentes regimes operacionais. Segundo, validação empírica das oito propriedades formais em instâncias produtivas da plataforma de referência, com instrumentação adequada para registro de invariantes. Terceiro, exploração de generalizações da teoria para domínios além de engenharia de software — governança organizacional, sistemas de tomada de decisão distribuída, arquiteturas cognitivas para agentes em ambientes regulados.

A SMRNC é, neste estágio, teoria fundacional madura o suficiente para ancorar implementação operacional, propriedade intelectual e investigação científica subsequente. Esta versão registra-a no estado em que se encontra em abril de 2026, como base para a próxima fase de seu desenvolvimento.

---

## 19. Apêndice A — Formalização matemática

Esta seção registra a formalização matemática mínima necessária para fundamentar as afirmações operacionais das seções anteriores. Definições e propriedades são apresentadas de modo conciso; demonstrações detalhadas são objeto de trabalho subsequente.

### A.1 Estado contextual

Seja **𝓒** o conjunto de todos os blocos de contexto possíveis (manifestos, históricos, sínteses). Um estado da rede no instante n é definido como:

```
C(n) = (B(n), R(n), P(n))
```

onde:
- **B(n) ⊆ 𝓒** é o conjunto de blocos canonicamente existentes em n.
- **R(n) ⊆ B(n) × B(n)** é a relação hereditária: (b₁, b₂) ∈ R(n) sse b₁ é pai de b₂.
- **P(n): B(n) → {Ativo, Latente, Arquivado-V, Arquivado-R, Arquivado-E, Banido}** é a função que atribui estado de ciclo de vida a cada bloco existente.

### A.2 Equação recursiva

A transição é dada por:

```
C(n+1) = f(C(n), A(n))
```

onde **A(n) = (b, c, r)** representa a ação no instante n: o bloco *b* atuante, o subconjunto *c ⊆ B(n)* do contexto efetivamente carregado para a chamada ao gateway LLM, e o resultado *r* produzido pela chamada.

A função **f** decompõe-se em três operações compositoriamente aplicadas:

```
f(C(n), A(n)) = π_estado ∘ π_relação ∘ π_blocos (C(n), A(n))
```

- **π_blocos** atualiza B(n+1) = B(n) ∪ B_novo(r), onde B_novo(r) é o conjunto de blocos eventualmente criados pelo resultado r (zero, um ou mais).
- **π_relação** atualiza R(n+1) acrescentando arestas (b, b_novo) para cada b_novo ∈ B_novo(r).
- **π_estado** atualiza P(n+1) refletindo transições de ciclo de vida deflagradas pela ação.

### A.3 Invariantes

A SMRNC impõe os seguintes invariantes sobre toda sequência de transições:

**I1 — Cadeia primária.** Existe uma sequência ordenada (g₁, g₂, g₃) ⊆ B(n) com (g₁, g₂) ∈ R(n) e (g₂, g₃) ∈ R(n), e esta sequência é constante para todo n após inicialização. Os g_i são os membros da trindade.

**I2 — Disjunção de linhagens.** Para todo b ∈ B(n) com b ∉ {g₁, g₂, g₃}, exatamente um dos seguintes é verdadeiro: existe caminho ascendente em R(n) de b até g₂ (passando apenas por blocos da Auditoria), ou existe caminho ascendente até g₃ (passando apenas por blocos da Construção). Caminhos cruzados não existem.

**I3 — Fan-out operacional.** Para todo b ∈ B(n), o conjunto {c ∈ B(n) : (b,c) ∈ R(n) ∧ P(n)(c) = Ativo} tem cardinalidade ≤ 3.

**I4 — Estabilidade da trindade.** Para todo n, P(n)(g_i) ∈ {Ativo, Latente} para i ∈ {1,2,3}. Os blocos da trindade nunca transitam para estados de Arquivado ou Banido.

**I5 — Monotonicidade da existência canônica.** B(n+1) ⊇ B(n) em ausência de operações explícitas de banimento. Banimento não remove o bloco de B(n+1), apenas altera P(n+1)(b) para Banido.

A função f é definida como o operador maximal que preserva I1–I5 sobre toda sequência de ações.

### A.4 Cap operacional

Definindo o conjunto operacional ativo como **A(n) = {b ∈ B(n) : P(n)(b) = Ativo}**, e impondo I3 recursivamente sobre uma árvore de profundidade k a partir da raiz operacional, segue:

```
|A(n)| ≤ Σ_{i=0}^{k} 3^i = (3^(k+1) - 1) / 2
```

Para k = 5 (profundidade canônica NC-0 a NC-4 + raiz), o limite teórico é (3⁶ − 1) / 2 = 364 blocos simultaneamente ativos.

### A.5 Função canônica de criação

A criação de um novo bloco é função:

```
criar : B × Manifesto × InheritedContext × NC × Modo → B
```

onde:
- B é o conjunto de blocos pais admissíveis (b ∈ B(n) com autoridade de criação no nível alvo).
- Manifesto é o registro de identidade inicial do bloco.
- InheritedContext é o contexto opcional herdado em casos de renascimento (Seção 13).
- NC é o nível contextual atribuído ao bloco criado.
- Modo é o modo de execução vigente (Seção 11).

A função impõe verificação simbólica prévia (autoridade do pai, validade do NC frente ao pai, conformidade com modo) antes de qualquer alocação de recurso.

---

## 20. Apêndice B — Glossário

**Agente.** Bloco de contexto canônico na rede. Identifica-se por manifesto e trajetória; opera mediante chamadas ao gateway LLM. Equivalente ontológico de "contexto preservado".

**Ação A(n).** Chamada ao gateway de modelo de linguagem que, dado um subconjunto do contexto C(n), produz um resultado integrado de volta no estado C(n+1). Operações puramente mecânicas no kernel não são ações no sentido teórico.

**Auditor (G2).** Segundo membro da trindade. Linhagem da verificação. Mediador exclusivo de comunicação entre Fundador e Construtor.

**Banimento.** Estado terminal do ciclo de vida. Bloco preservado apenas como registro histórico, com extração prévia de padrões anti-erro.

**Cadeia hereditária.** Sequência G1→G2→G3 e suas linhagens descendentes. Invariante topológico fundacional da SMRNC.

**Cap operacional cognitivo.** Limite máximo de blocos simultaneamente em operação ativa, fixado pela árvore ternária de profundidade igual ao número de níveis NC operacionais.

**Construtor (G3).** Terceiro membro da trindade. Linhagem da execução. Recebe direção via Auditor; instancia especialistas e executores em sua sub-rede.

**Contexto C(n).** Estado total da rede no instante n: conjunto de blocos existentes, relações hereditárias e estados de ciclo de vida. Unidade ontológica primária da SMRNC.

**Equação recursiva.** C(n+1) = f(C(n), A(n)). Lei fundamental que rege a dinâmica da rede.

**Existência canônica.** Estado de um bloco registrado no núcleo da rede, persistente, barato, distinto de operação ativa.

**Fan-out 3.** Limite máximo de filhos diretos simultaneamente ativos por bloco em operação.

**Fundador (G1).** Primeiro membro da trindade. NC-5. Origem da instância e custódia da Lei Zero.

**Geração (G).** Eixo de posicionamento que registra a profundidade do bloco na cadeia hereditária. Ortogonal ao Nível Contextual.

**Identidade-por-prática.** Princípio segundo o qual a identidade de um agente é o sedimento de sua trajetória acumulada, não o manifesto inicial.

**Lei Zero.** Autoridade humana absoluta sobre a rede, mediada por chave de hash. Sobrepõe-se a qualquer decisão simbólica ou neural.

**Modo Adaptativo / Rígido / Personalizado.** Três modos canônicos de execução, parametrizáveis por instância ou sub-rede, que regulam o grau de autonomia da rede em decisões de criação e decomposição.

**Nível Contextual (NC).** Eixo de posicionamento que define capacidade cognitiva e autoridade do bloco. Escala canônica NC-0 a NC-5.

**Operação ativa.** Estado transitório em que o contexto de um bloco está sendo apresentado ao gateway LLM. Estado custoso, regulado por cap.

**Quarentena cognitiva.** Mecanismo formal de aprendizado a partir de fracasso, com extração de padrão anti-erro e possibilidade de renascimento via inherited_context.

**Renascimento.** Reuso de missão original de um bloco fracassado mediante criação de novo bloco com inherited_context que carrega a missão e o padrão anti-erro extraído.

**Trindade.** Estrutura formada por G1, G2 e G3. Singular, vitalícia, inviolável e não-decadente.

---

## 21. Referências

A presente versão registra-se em diálogo com os seguintes trabalhos. A varredura comparativa completa é objeto do documento `NEXUS_V3_VARREDURA_COMPARATIVA.md`, ao qual se remete o leitor para detalhamento.

### 21.1 Documentos internos da plataforma de referência

Nexus V3 — *Princípios Fundamentais da Refundação*, abril de 2026 (`NexusV3/doc/NEXUS_V3_PRINCIPIOS_FUNDAMENTAIS.md`).

Nexus V3 — *Varredura Comparativa frente ao Estado da Arte 2026*, abril de 2026 (`NexusV3/doc/NEXUS_V3_VARREDURA_COMPARATIVA.md`).

Observador — *Teoria SMRNC v1.0*, dezembro de 2025 (`nexuside/OBSERVADOR_TEORIA_SMRNC.md`). Documento histórico, preservado como primeiro registro formal da teoria.

NexusV2 — *Manifesto das Quatro Leis da IA*, *Protocolo de Níveis de Consciência*, *Protocolo Operacional Unificado*, *Arquitetura de Comunicação Multiagente*, *Framework de Criação de Agentes* (raiz do repositório NexusV2).

### 21.2 Frameworks multiagente correlatos

Microsoft AutoGen. Documentação oficial e artigos associados (2023–2026).

LangChain LangGraph. Documentação oficial (2024–2026).

CrewAI. Documentação oficial (2024–2026).

MetaGPT. Hong et al., 2023, com revisões subsequentes.

Paperclip — *The human control plane for AI labor*. paperclipai/paperclip, MIT (2026).

### 21.3 Bases acadêmicas

Bases formais de hierarchical reinforcement learning, BDI hierárquico, propagação simbólica de erro em sistemas multiagente, e arquiteturas com camada explícita de contexto (Snowflake Agent Context Layer, Stanford ACE, Persistent Identity in AI Agents). Detalhamento bibliográfico em `NEXUS_V3_VARREDURA_COMPARATIVA.md`.

---

**Fim do documento.**
