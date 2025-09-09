[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/tkRZlofH)

# EP02

O objetivo desta atividade é construir as funções designadas usando NetworkX.

## Orientações Gerais

* Use estritamente a estrutura já disponível, não altere nomes de arquivos ou sua localização e não altere o nome das funções, porque isto poderá inviabilizar a execução automática de testes durante o push do repositório;

* Os grupos devem implementar as soluções exclusivamente através da representação e manipulação de grafos usando NetworkX, juntamente com construções gerais de Python quando indispensável;

* Organize o código de forma consistente para facilitar sua legibilidade e apresente documentação apenas se necessário a sua compreensão. Por exemplo, evite espaçamentos entre linhas ou identação inconsistentes; use nomes de funções/variáveis significativos, documente o propósito de novas funções adicionadas e blocos lógicos mais complexos;

* Cada grupo deverá realizar este trabalho de forma individual, apresentando sua própria resposta. As respostas serão inspecionadas visualmente e mecanicamente com ferramentas especializadas. Nesta inspeção, caso seja detectada cópia de resposta, o(s) grupo(s) envolvido(s) sofrerão penalidade na nota e poderão ficar com nota 0; Caso seja detectado o uso de código gerado, a questão envolvida receberá 0 pontos;

* É importante salientar que é de responsabilidade do grupo manter o sigilo sobre sua solução. Para tal, não deixe sua solução em locais de visibilidade pública e acesso trivial;

* O trabalho deve ser realizado estritamente em grupo. A realização e entrega individual será penalizada com diminuição de 30% do valor da nota. Casos excepcionais, tais como assistência domiciliar ou desistência/indisponibilidade de membro(s) do grupo devem ser comunicados com antecedência.

## Entrega:

* Realize *push* com a versão final do repositório até o prazo definido na atividade do Google Classroom;

* Durante a fase de correção, será considerada a execução mais recente de workflows do Actions. No entanto, a equipe de ensino poderá também re-executar workflows, caso necessário;

* Caso seu projeto contenha algum erro de compilação ou testes não executam através do Actions, este não poderá ser corrigido;

* A participação de cada membro será comprovada através do histórico de edições e *commits* do repositório. A nota será dada apenas para aqueles que editarem efetivamente o repositório, utilizando o login específico atribuído no Team do GitHub (conta vinculada ao seu @ccc.ufcg.edu.br);
 
* Caso o repositório seja editado após o prazo para entrega, a atividade será considerada como reposição. Caso o grupo não tenha mais direito a reposição, não será contabilizada pontuação para a atividade.

## Organização do Repositório

* O folder `data` contém arquivos para construção de grafos utilizados nos testes com imagens para vizualização quando possível;
* O folder `src` contém os arquivos onde as funções solicitadas neste exercício devem ser implementadas;
* o folder `test` contém testes automáticos para cada uma das funções a serem implementadas. Estes testes são automaticamente executados durante a submissão (*push*) de cada *commit* do repositório. Para executar estes testes no VSCode, use o seguinte comando no terminal, a partir do folder principal (como exemplo, considere a questão Q01). Dependendo da sua instalação, o executável de python pode ter outras denominações, como `python3`:

      python -m unittest test/test_Q01.py
 
 

* No folder principal, os trechos de código `main-<questão>.py` apresentam um ambiente para teste manual de cada função. Este código poderá gerar exceções para implementações incompletas/incorretas. O código `draw_NTG.py` pode ser utilizado para visualização de grafos do folder `data`;


* O folder `gtufcg` é um submódulo do git. Ao clonar este repositório, o conteúdo de gtufcg poderá não ser copiado. Assim, para carregar o seu conteúdo, execute os seguintes comandos no terminal, a partir do diretório raiz deste repositório:

        git submodule init

        git submodule update

## Domínio do Problema: Navegação no Tráfego Urbano

Com o crescimento das cidades e o aumento do número de veículos nas vias, navegação eficiente no tráfego urbano tornou-se um desafio crucial para a mobilidade urbana. Os sistemas de navegação desempenham um papel fundamental ao auxiliar motoristas a encontrar rotas mais rápidas ou eficientes, considerando fatores como a distância, o tempo de viagem e as condições de tráfego em tempo real.

Nesse contexto, a modelagem de redes de tráfego urbano utilizando grafos direcionados e ponderados é uma abordagem poderosa. Neste exercício, denominaremos estes grafos como ***network traffic graphs*** (NTG). Cada cruzamento ou ponto de interesse da cidade pode ser representado como um vértice, enquanto cada direção em uma estrada ou via que conecta dois pontos é representada como um arco. Os pesos associados aos arcos podem representar diversas métricas, como a distância física, o tempo estimado de viagem ou até mesmo penalidades associadas ao congestionamento.

Por meio de bibliotecas como NetworkX, é possível construir, visualizar e analisar esses grafos de forma eficiente, permitindo a exploração de soluções práticas para problemas como:

* Cálculo de rotas mais curtas entre dois pontos da cidade.
* Simulação de congestionamento e seus impactos na mobilidade.
* Identificação de gargalos críticos na infraestrutura urbana.
* Proposta de melhorias na malha viária para reduzir o tempo médio de viagem.



## Questões

O exercício proposto utiliza dados fictícios de sistemas de navegação modelados em um NTG definido da seguinte forma.

**Vértices**:  Cada vértice (node) representa um cruzamento, ponto de interesse ou marco urbano. Atributos dos vértices incluem:
 * Type: Tipo do ponto de interesse (e.g., residential, comercial, park, school, intersection, industrial, etc.).
 * Coordinates: Coordenadas geográficas que podem ser usadas para mapeamento ou análise.

**Arcos (Edges)**: Os arcos representam trechos de estradas ou vias que conectam dois pontos de interesse em uma direção específica.
Atributos dos arcos incluem:
 * `Distance`: Distância entre os terminais.
 * `Travel_Time`: Tempo necessário para percorrer o trecho em condições normais.
 * `Speed_Limit`: Velocidade máxima permitida no trecho.
 * `Traffic_Level`: Nível de tráfego no trecho (e.g., low, medium, high). Valores variam entre 1(low) e 10(high). O valor 5 corresponde a medium.

Como exemplo, considere o NTG da figura abaixo o qual iremos referenciar neste exercício como `NTG01`. Nesta figura, o rótulo dos arcos representa os valores dos atributos `Distance` (D), `Travel_Time` (T), `Speed_Limit` (S) e `Traffic_Level`, respectivamente.

![width:500 height:300](data/NTG01.png)


### Q01

O acesso a certos pontos de interesse pode ficar difícil ou até mesmo impedido devido a ocorrências como acidentes, eventos ou desastres naturais. Dizemos que estes pontos estão congestionados. Para facilitar o fluxo de transito é importante evitar que trechos que levam a estes pontos sejam incluídos nas rotas dos motorista e que alertas sejam emitidos a fim de que estes trechos sejam evitados. Neste contexto, existem três tipos de trechos:

* *heavy traffic* - trechos que ligam diretamente dois pontos de interesse congestionados em qualquer sentido;
* *upstream* - trechos que levam diretamente de pontos não congestinados para pontos congestionados;
* *free* - trechos que ligam dois pontos de interesse não congestionados ou ligam um ponto congestionado para um ponto não congestionado.

Implemente a função **traffic_jam** que recebe um NTG `g` como entrada, uma lista de pontos de interesse  congestionados `p_list`, e retorna um par de listas de arcos, sendo a primeira com os arcos do tipo *heavy traffic* e a segunda com arcos do tipo *upstream*.

Como exemplo, considere o `NTG01` e a seguinte lista de pontos de interesse `['D', 'F', 'H']`. A função deve retornar o seguinte par de listas (listas não precisam ser ordenadas):

      [('H', 'D'), ('D', 'F'), ('F', 'H')]
      [('E', 'H'), ('C', 'D'), ('A', 'D')]

A figura abaixo destaca estes arcos no grafo:

![](data/heavy_traffic.png)

> **Dica**: Use o conceito de corte de arcos para determinar os arcos do tipo *upstream*.
> 
  
Arquivos:

* src/Q01.py (local onde a função deve ser construída)
* test/test_Q01.py (testes automáticos)
* main_Q01.py (exemplo de uso da função)

### Q02

Pontos de articulação são pontos de interesse que se ficarem bloqueados irão impedir o tráfego de veículos entre dois ou mais outros pontos. 

Implemente a função `articulation_points` que recebe um NTG `g` como entrada, um tipo de ponto de interesse `itype` e retorna uma lista com todos os pontos de articulação deste tipo em `g`.

Como exemplo, para `NTG01` e o tipo `intersection` a função deve retornar (a lista não precisa estar ordenada):

      ['C', 'F']

São tipos de pontos de interesse válidos:

      p_types = ["residential", "commercial", "intersection", "park", "school", "hospital", "mall"]

> **Dica**: Considere o conceito de vértice de corte e como ele é definido em dígrafos.

Arquivos:

* src/Q02.py (local onde a função deve ser construída)
* test/test_Q02.py (testes automáticos)
* main_Q02.py (exemplo de uso da função)


### Q03

Uma das formas de amenizar o tráfego urbano é a construção de sistemas de metrô subterrâneos. Estes sistemas são construídos para facilitar o deslocamento de pedestres entre pontos de interesse, contribuindo para a diminuição na circulação de carros. Devido ao custo inerente da obra e seu impacto ambiental, dado um certo conjunto de pontos, a rede de metrô deve prover exatamente um caminho entre estes pontos e o comprimento total dos trechos entre os pontos deve ser o menor possível.

Implemente a função `underground_estimate` que recebe um NTG `g` como entrada, uma lista de pontos de interesse `p_list` e retorna uma tupla com as seguintes informações:

* Uma estimativa do comprimento da rede, representado pela soma da estimativa do comprimento dos trechos;
* Um novo grafo representando os trechos a serem construídos entre os pontos de interesse. Cada arco deve conter o atributo `Distance` referente ao comprimento estimado do trecho no grafo base do NTG (distância).

Como exemplo, para 'NTG01' e os pontos `['B', 'E', 'G', 'H', 'A']`, a função deve retornar o seguinte:

      estimativa: 450
      arestas do grafo: 
      [('B', 'A', {'Distance': 50}), 
       ('E', 'H', {'Distance': 90}), 
       ('G', 'A', {'Distance': 120}), 
       ('H', 'A', {'Distance': 190})]

> **Dica**: A questão envolve identificar uma árvore geradora de menor peso em um grafo completo formado pelo conjunto de pontos de interesse apenas, onde as distâncias entre cada par de vértices é o peso do menor caminho no grafo base do NTG.

Arquivos:

* src/Q03.py (local onde a função deve ser construída)
* test/test_Q03.py (testes automáticos)
* main_Q03.py (exemplo de uso da função)

### Q04

Para fins de monitorização das condições de tráfego, é importante determinar quando uma via está prestes a ficar congestionada. 
Para tal, podemos estimar a capacidade máxima de veículos em cada trecho.

Se assumirmos que os carros mantêm uma distância mínima segura entre si e se deslocam na velocidade máxima permitida, podemos calcular a capacidade máxima instantânea da via.
A distância segura entre carros pode ser aproximada usando a **regra dos 2 segundos**, que afirma que um veículo deve manter uma distância de pelo menos dois segundos do veículo à frente para evitar colisões.

A distância segura entre veículos, $D_s$, é calculada como:

$𝐷_𝑠 = \frac{Y}{2}$

onde $Y$ é a velocidade máxima do trecho (em metros por segundo) e 2 é um fator de conversão baseado no tempo de reação humana.

O número máximo de carros no trecho, $N$, é calculado como: 

$N = \frac{X}{D_s}$

onde $X$ é o comprimento do trecho.

Por exemplo, se um trecho tem $500$ m e a velocidade máxima é $72$ Km/h ($20$ m/s), então:

$D_s = \frac{20}{2} = 10$ metros

$N = \frac{500}{10} = 50$ carros

Isso significa que $50$ carros podem ocupar o trecho simultaneamente de forma segura e sem gerar congestionamentos.

Implemente a função `capacity` que recebe um NTG `g` como entrada, uma lista de arcos `a_list` e retorna um dicionário com a capacidade associada a cada arco da lista. A capacidade de cada arco é medida em termos do número máximo de carros no trecho $N$ de acordo com a fórmula acima. Note que os valores de $Y$ e $X$ correspondem aos atributos `Speed_Limit` e `Distance` de cada arco. Considere que nos NTGs deste exercício, `Speed_Limit` está definido em Km/h (é necessário converter para m/s) e `Distance` em metros. O cálculo de $D_s$ e $N$ deve ser arredondado para 0 casas decimais. Use a função `round` de Python.

Como exemplo, para `NTG01`, e o conjunto de todos os seus arcos, a função deve retornar o seguinte dicionário:

      {('A', 'B'): 7, ('A', 'D'): 12, ('A', 'G'): 12, 
       ('B', 'C'): 75, ('B', 'A'): 7, ('C', 'D'): 67, 
       ('C', 'E'): 12, ('D', 'F'): 12, ('E', 'G'): 67, 
       ('E', 'H'): 13, ('F', 'H'): 10, ('F', 'A'): 14, 
       ('G', 'C'): 50, ('H', 'D'): 75}

A figura abaixo mostra uma representação das capacidades no grafo:

![](data/cap.png)


Arquivos:

* src/Q04.py (local onde a função deve ser construída)
* test/test_Q04.py (testes automáticos)
* main_Q04.py (exemplo de uso da função)

### Q05

 É comum, em determinados períodos do dia ou mesmo em dias específicos, ocorrer tráfego mais intenso entre pontos específicos de interesse que não necessariamente são adjacentes. Neste caso, é importante medir a capacidade máxima de veículos se deslocando entre estes pontos, considerando as diferentes opções de caminho a fim de poder melhor distribuir o tráfego no planejamento de rotas. 

Construa a função `flow_analysis` que recebe um NTG `g` como entrada, um ponto de interesse de origem `s` e um ponto de interesse de destino `t` e retorna uma rede de fluxo `flow_net` representada por todos os caminhos simples de `s` para `t` em `g`, onde a capacidade é definida pelo atributo `capacity` o qual é calculado de acordo com as regras definidas na Questão 4. Observe que `flow_net` inclui apenas os vértices e arcos referentes aos caminhos simples de `s` para `t` em `g`. A função também retorna o valor do fluxo máximo nesta rede, um fluxo máximo, a partição de vértices para o cálculo de um corte mínimo e o corte mínimo (o conjunto de arcos que ficarão saturados quando um fluxo máximo for atingido).

Como exemplo, para `NTG01`, sendo a origem `A` e o destino `H`, a função retorna:

* `flow_net`, onde conjunto de vértices e arcos com o valor do atributo `capacity` é:

      ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'] 
      {('A', 'B'): 7, ('A', 'D'): 12, ('A', 'G'): 12, ('B', 'C'): 75, 
       ('C', 'D'): 67, ('C', 'E'): 12,  ('D', 'F'): 12, ('E', 'H'): 13, 
       ('F', 'H'): 10, ('G', 'C'): 50}

* Valor do fluxo máximo: 

      22
* Um fluxo máximo:

      {'A': {'B': 7, 'D': 3, 'G': 12}, 'B': {'C': 7}, 'C': {'D': 7, 'E': 12}, 'D': {'F': 10}, 'E': {'H': 12}, 'F': {'H': 10}, 'G': {'C': 12}, 'H': {}}

* Partição X de vértices que determina o corte mínimo:

      {'A', 'C', 'G', 'D', 'B', 'F'}

* Um corte mínimo:

      [('F', 'H'), ('C', 'E')]


A figura abaixo ilustra a rede de fluxo, com o fluxo máximo:

![](data/flow_net.png)

> **Dica**: Utilize funções de Networkx para cálculo do fluxo máximo e corte mínimo e do corte de saída para um conjunto de vértices. Para determinar os caminhos simples entre dois vértices, utilize a função `all_simple_edge_paths`.



Arquivos:

* src/Q05.py (local onde a função deve ser construída)
* test/test_Q05.py (testes automáticos)
* main_Q05.py (exemplo de uso da função)
