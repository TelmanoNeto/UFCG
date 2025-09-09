[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/OEIwiXWb)

# EP01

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

* O folder `src` contém os arquivos onde as funções solicitadas neste exercício devem ser implementadas;
* o folder `test` contém testes automáticos para cada uma das funções a serem implementadas. Estes testes são automaticamente executados durante a submissão (*push*) de cada *commit* do repositório. Para executar estes testes no VSCode, use o seguinte comando no terminal, a partir do folder principal (como exemplo, considere a questão Q01). Dependendo da sua instalação, o executável de python pode ter outras denominações, como `python3`:

      python -m unittest test/test_Q01.py
 
 

* No folder principal, os trechos de código `main-<questão>.py` apresentam um ambiente para teste manual de cada função;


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

![width:500 height:300](data/ntg01.jpg)


### Q01

Implemente a função **best_path** que recebe um NTG `g` como entrada, a indicação de dois pontos de interesse `s` e `t`, um nome de um atributo que será considerado para definição do peso, `attr`, e retorna uma lista com os caminhos de menor custo (peso). Qualquer um dos atributos pode ser indicado como peso, mas um tratamento especial pode ser necessário, dependendo do atributo:

* `Distance`, `Travel_Time` e `Traffic_Level` podem ser usados diretamente como peso. Por exemplo, para `NTG01`, a chamada `best_path(NTG01,'A','H','Distance')` deve retornar: `[['A', 'D', 'F', 'H'], ['A', 'B', 'C', 'E', 'H']]` (em qualquer ordem), neste caso, da mesma forma que `best_path(NTG01,'A','H','Travel_Time')`
* `Speed_Limit` deve ser convertido para um valor "complementar" em relação a um valor alto de velocidade porque trechos com limites maiores de velocidade podem ser mais rápidos. Neste caso, o valor do peso deve ser calculado como $max-v$, onde $max$ é um limite máximo de velocidade permitida. Por exemplo, para `NTG01`, a chamada `best_path(NTG01,'A','H','Speed_Limit')` deve retornar `[['A', 'D', 'F', 'H']]`.

> Dicas:
> 
> Use a função shortest_path, indicando como peso (*weight*) o atributo escolhido 
> 
> Adicione um atributo às arestas do grafo para guardar o valor complementar de `Speed_Limit`, considerando as regras acima.
  
Arquivos:

* src/Q01.py (local onde a função deve ser construída)
* test/test_Q01.py (testes automáticos)
* main_Q01.py (exemplo de uso da função)

### Q02

Na prática, o melhor caminho deve ser calculado como uma combinação dos diferentes atributos. Para tal, é importante normalizar todos os valores para um único intervalo [0,1]. Para normalizar, vamos considerar que a seguinte fórmula:

            valor_normalizado = (valor - min) / (max - min)

onde `min` e `max` são os valores mínimo e máximo que o atributo pode receber. Neste exercício, vamos considerar as seguintes faixas de valores:

      ranges = {
            'Distance': (2, 15),        # (min, max)
            'Travel_Time': (1, 25),
            'Speed_Limit': (25, 100),
            'Traffic_Level': (1, 10),
      }

Podemos também atribuir pesos para os atributos, por exemplo:

      weights = {
            'Distance': 0.3,
            'Travel_Time': 0.4,
            'Speed_Limit': 0.2,
            'Traffic_Level': 0.1,
      }

onde a soma dos pesos será sempre 1.

Assim, o peso para cada arco será calculado como a soma dos valores de todos os atributos com os pesos associados. Por exemplo, considere o arco `('H', 'D', {'Source': 'H', 'Target': 'D', 'Distance': 3, 'Travel_Time': 6, 'Speed_Limit': 30, 'Traffic_Level': 5})`.
O peso composto deste arco deve ser calculado da seguinte forma:

      d_norm = (3 - 2) / (15 - 2)
      t_norm = (6 - 1) / (25 - 1)
      s_norm = (30 - 25) / (100 - 25)
      l_norm = (5 - 1) / (10 - 1)

      peso_composto = d_norm*weights['Distance'] + 
                      t_norm*weights['Travel_Time'] +
                      (1-s_norm)*weights['Speed_Limit'] + 
                      l_norm*weights['Traffic_Level]

Note que para `Speed_Limit` consideramos o valor normalizado invertido tal como explicado na questão anterior.

Implemente a função `best_composite_path` que recebe um NTG `g` como entrada, a indicação de dois pontos de interesse `s` e `t`, um dicionário com pesos para os atributos `attr_w` e retorna uma lista com os caminhos de menor custo (peso), considerando o peso composto definido acima. 

Como exemplo:

* Para a chamada `best_composite_path(NTG01,'A','H',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1})`
a função deve retornar: `[['A', 'D', 'F', 'H']]`
* Para a chamada `best_composite_path(NTG01,'A','H',{'Distance': 0.1,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.7})`, a função deve retornar:
`[['A', 'G', 'C', 'E', 'H']]`
* Para a chamada `best_composite_path(NTG01,'A','H',{'Distance': 0.8,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.0})`, a função deve retornar: `[['A', 'B', 'C', 'E', 'H']]` 


Arquivos:

* src/Q02.py (local onde a função deve ser construída)
* test/test_Q02.py (testes automáticos)
* main_Q02.py (exemplo de uso da função)



### Q03


Ciclos em um NTG indicam rotas que levam o tráfego de volta ao mesmo local. Esses ciclos podem representar rotas circulares ou ineficiências.

Implemente a função `find_warning_cycles` que recebe um NTG `g`, a indicação de um vértice `s` e retorna os ciclos do qual o vértice participa, onde o ciclo tem tamanho de 2 a 4 com pelo menos um trecho com nível de tráfego (`Traffic_Level`) maior que 5.

Como exemplo, para a chamada `find_warning_cycles(NTG01,'F')`, o retorno deve ser:
`[['F', 'H', 'D'], ['F', 'A', 'D']]`.
Note que a função pode retornar os ciclos em qualquer ordem e a lista que representa o ciclo deve começar pelo vértice indicado, não sendo necessário repeti-lo no final da lista.

> Dica: Use a função `simple_cycles` de networkx.

Arquivos:

* src/Q03.py (local onde a função deve ser construída)
* test/test_Q03.py (testes automáticos)
* main_Q03.py (exemplo de uso da função)

### Q04

NTGs podem ser grafos muito grandes. No mundo real, possuem milhares/milhões de vértices. Por este motivo, análises sobre estes grafos são sempre feitas em termos de subgrafos que representam sub-regiões de interesse.
Implemente a função `neighborhood` que recebe como entrada um NTG `g`, um vértice `s`, um limite de distância `threshold` e retorna um subgrafo formado por todos vértices que estão a uma certa distância do vértice menor ou igual ao threshold. 

Por exemplo, para a chamada `neighborhood(G,'A',10)`, o retorno deve ser o subgrafo com vértices `['A', 'B', 'C', 'D']` e arcos 
`[('A', 'B'), ('A', 'D'), ('B', 'C'), ('B', 'A'), ('C', 'D')]`

> Dica: Use a função `shortest_path_length` de networkx

Arquivos:

* src/Q04.py (local onde a função deve ser construída)
* test/test_Q04.py (testes automáticos)
* main_Q04.py (exemplo de uso da função)

### Q05

Pontos de interesse com expectativa de tráfego muito alto podem indicar possíveis gargalos à circulação eficiente de veículos. Tais pontos usualmente possuem várias vias cruzando, especialmente as que possuem um nível alto de tráfego.

Implemente a função `bottlenecks` que recebe um NTG `g` como entrada e um valor `threshold` e determina o(s) vértice(s) do tipo `intersection` com expectativa de tráfego maior que o threshold.

Para calcular a expectativa de tráfego consider a seguinte fórmula.
A expectativa de tráfego é a soma ponderada dos valores do atributo `Traffic_Level` dos arcos de entrada e saída do vértice.

Por exemplo, para o vértice `C` de `NTG01`, a expectativa de tráfego é 21, enquanto que para o vértice `'F'` é 25. Para a chamada `bottlenecks(NTG01,20)`, o retorno deve ser: `['C', 'F']`. Para a chamada `bottlenecks(NTG01,24)`, o retorno deve ser `['F']`.

Arquivos:

* src/Q05.py (local onde a função deve ser construída)
* test/test_Q05.py (testes automáticos)
* main_Q05.py (exemplo de uso da função)
