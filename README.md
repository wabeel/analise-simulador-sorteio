# Análise do Simulador de Sorteio

## Sobre o projeto

Este projeto foi desenvolvido para colocar em prática conhecimentos de **Python, análise de dados, estatística e Machine Learning**.

A ideia surgiu a partir da curiosidade de investigar se um simulador de sorteios gera resultados compatíveis com uma distribuição uniforme e se seria possível identificar algum padrão nos resultados utilizando dados históricos. Como os sorteios são baseados em eventos aleatórios, o projeto também explora até que ponto um modelo de Machine Learning consegue utilizar a frequência histórica dos números para realizar previsões.

O objetivo não é criar um método para prever uma loteria, mas sim utilizar o problema como um experimento prático para aplicar conceitos de ciência de dados.

---

## Objetivos

* Simular sorteios de números
* Analisar a frequência dos números sorteados
* Investigar possiveis evidências de viés nos resultados
* Aplicar um teste estatístico de qui-quadrado
* Utilizar dados históricos como entrada para um modelo de Machine Learning
* Avaliar o desempenho do modelo por meio de diferentes métricas
* Interpretar os resultados e identificar limitações da abordagem utilizada

---

## Tecnologias utilizadas

* Python 
* Pandas 
* Matplotlib
* SciPy 
* Scikit-learn

---

## Metodologia

### 1. Simulação dos sorteios

Foi criada uma função responsável por gerar os sorteios, permitindo definir a quantidade de sorteios desejada.

Cada sorteio contém 6 números entre 1 e 60 sem repetição, e os números são organizados em ordem crescente.

A função utiliza a biblioteca `random` do Python para gerar os numeros.

---

### 2. Preparação e análise dos dados

Os resultados dos sorteios são armazenados em um DataFrame utilizando o Pandas.

Para analisar a frequência de cada número, as seis colunas correspondentes aos números sorteados são transformadas em uma única coluna. Dessa forma, é possível contar quantas vezes cada número entre 1 e 60 apareceu durante os sorteios.

---

### 3. Teste estatístico

Foi utilizado o teste de qui-quadrado para verificar se a frequência observada dos números era compatível com uma distribuição uniforme.

A hipótese considerada foi:

* **H₀ (hipótese nula):** os números seguem uma distribuição uniforme;
* **H₁ (hipótese alternativa):** os números não seguem uma distribuição uniforme.

A frequência esperada foi calculada considerando que os 60 números deveriam possuir a mesma frequência esperada em uma distribuição uniforme.

Foram armazenados os p-values obtidos nos 30 testes para a análise.

---

### 4. Machine Learning

Após a análise estatística, foi criado um segundo conjunto de dados para experimentar um modelo de Machine Learning.

Para cada número entre 1 e 60, foram utilizadas duas informações principais:

* **Frequência:** quantidade de vezes que o número havia aparecido nos sorteios anteriores;
* **Apareceu:** variável utilizada como alvo, indicando se o número apareceu ou não no sorteio atual.

A frequência histórica foi utilizada como **feature**, enquanto `apareceu` foi utilizada como **target**.

Foi utilizado um modelo de **Regressão Logística** para tentar identificar uma relação entre a frequência histórica de um número e se apareceria no sorteio seguinte.

---

## Resultados

### Análise estatística

Foram realizados 30 testes de qui-quadrado.

```text
Quantidade de testes: 30
Menor p-valor: 0.027704773980339017
Maior p-valor: 0.9480658030584886
```

A maior parte dos resultados não apresentou evidência suficiente para rejeitar a hipótese de uma distribuição uniforme.

### Distribuição das frequências

O gráfico abaixo apresenta a frequência dos números nos sorteios analisados.

![Frequência dos números nos sorteios](img/frequencia_numeros.png)

A visualização permite observar as diferenças naturais de frequência que podem ocorrer mesmo quando os números são aleatórios.

---

## Resultados do Machine Learning

O modelo de Regressão Logística apresentou os seguintes resultados:

| Métrica   | Resultado |
| --------- | --------: |
| Accuracy  |    90,50% |
| Precision |      0,00 |
| Recall    |      0,00 |

Apesar da accuracy de aproximadamente 90%, o resultado não representa uma capacidade real de previsão.

O modelo classificou todas as observações como 0, ou seja, previu que os números não apareceriam no sorteio.

```text
Quantidade de 0 nas previsões: 11988
Quantidade de 1 nas previsões: 0
```

A matriz de confusão foi:

```text
[[10849     0]
 [  1139     0]]
```

Isso ocorreu pois, a maior parte das observações representa números que não apareceram no sorteio, enquanto uma parcela menor representa os números que apareceram. Dessa forma, o modelo conseguiu obter um accuracy elevado simplesmente escolhendo a classe que mais aparece, sem apresentar capacidade útil para identificar os números que realmente apareceriam.

Esse resultado também demonstrou a importância de utilizar outras métricas além da accuracy na avaliação de modelos de classificação.

---

## Conclusões

A análise mostrou que os resultados produzidos pelo simulador são de maneira geral, compatíveis com o comportamento esperado de uma distribuição uniforme, não havendo evidências suficientes para afirmar a existência de um viés

A tentativa de utilizar a frequência histórica como variável para prever a ocorrência dos números também não apresentou resultados úteis.

O modelo acabou classificando todas as observações como 0, mostrando que uma accuracy elevada pode ser enganosa quando existe um forte desbalanceamento entre as classes.

---

## O que aprendi

Durante o desenvolvimento do projeto, foram praticados conceitos de :

* Manipulação e transformação de dados com Pandas;
* Visualização de dados com Matplotlib;
* Distribuição uniforme;
* Teste de hipótese;
* Teste de qui-quadrado;
* Interpretação de p-valores;
* Construção de datasets para Machine Learning;
* Regressão Logística;
* Accuracy, Precision e Recall;
* Matriz de confusão;

---

## Limitações

Este projeto utiliza sorteios simulado, portanto os resultados não devem ser interpretados como uma análise de uma loteria real.

o projeto tem como principal finalidade o **estudo e a aplicação prática de conceitos de análise de dados, estatística e Machine Learning**.



