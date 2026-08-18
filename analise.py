import pandas as pd
import matplotlib.pyplot as plt

from scipy.stats import chisquare
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.metrics import confusion_matrix

#importacao do simulador_sorteio.py 
from simulador_sorteio import gerar_sorteios

# TESTE ESTATISTICO QUI-QUADRADO
pvalues = []

for i in range (30):
    sorteios = gerar_sorteios(1000) 

    df = pd.DataFrame(
        sorteios,
        columns=["N1", "N2", "N3", "N4", "N5", "N6"]
)
   
    df_coluna_unica = df.melt(value_vars= df.columns, value_name="novacoluna")

#contagem da frequencia de cada numero sorteado
    frequencia = df_coluna_unica['novacoluna'].value_counts().reindex(range(1, 61), fill_value=0)

#frequencia esperada para cada numero sprteado com distribuicao uniforme.
    esperado = len(df_coluna_unica) / 60

    resultado = chisquare(f_obs=frequencia, f_exp=[esperado] * 60)

    pvalues.append(resultado.pvalue)

print("Quantidade de testes:", len(pvalues))
print("Menor p-valor:", min(pvalues))
print("Maior p-valor:", max(pvalues))

# DATASET PARA MACHINE LEARNING:
sorteios_ml = gerar_sorteios(1000)

df_ml = pd.DataFrame(sorteios_ml, columns=["N1", "N2", "N3", "N4", "N5", "N6"])

print("\nDataset ML:")
print("Linhas e colunas:", df_ml.shape)
print(df_ml.head())

# CRIACAO DE FEATURES:
dados_ml = []

#historico de sorteios anteriores para cada sorteio atual
for i in range(1, len(sorteios_ml)):
    historico = sorteios_ml[:i] # PEGA OS SORTEIOS ANTERIORES
    sorteio_atual = sorteios_ml[i] # PEGA O SORTEIO ATUAL

    contagem = {}

#frequencia de cada numero sorteado anteriormente
    for sorteio in historico:
        for numero_sorteado in sorteio:
          if numero_sorteado in contagem:
            contagem[numero_sorteado] += 1
          else:
              contagem[numero_sorteado] = 1

#verificacao se o numero sorteado no sorteio atual ja havia sido sorteado
    for numero in range(1, 61):
        frequencia_num = contagem.get(numero, 0)
        apareceu = 1 if numero in sorteio_atual else 0

        dados_ml.append((numero,frequencia_num, apareceu))

#TRANSFORMAR EM DATAFRAME: 
    df_dados_ml = pd.DataFrame(dados_ml, columns=["numero","frequencia", "apareceu"])

print(df_dados_ml.head())

#SEPARACAO DE FEATURES E TARGET:
X = df_dados_ml[["frequencia"]] #features
y = df_dados_ml["apareceu"] # aquilo que a maquina vai tentar prever

#TREINAMENTO: aqui separamos os dados em treino e teste, 80% para treino e 20% para teste
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

#MODELO DE MACHINE LEARNING: usei o modelo de regressao logistica
modelo = LogisticRegression()
modelo.fit(X_treino, y_treino)
previsoes = modelo.predict(X_teste)

# AVALIACAO: Aqui calculamos a acuracia, precision e recall do modelo de ML 
accuracy = accuracy_score(y_teste, previsoes)
precision = precision_score(y_teste, previsoes, zero_division=0)
recall = recall_score(y_teste, previsoes, zero_division=0)

matriz = confusion_matrix(y_teste, previsoes)

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)

print("Quantidade de 0 nas previsões:", (previsoes == 0).sum())
print("Quantidade de 1 nas previsões:", (previsoes == 1).sum())

print("\nMatriz de confusão:")
print(matriz)

#GRAFICO DE FREQUENCIA: 

frequencia.plot(kind="bar", figsize=(12, 6))

plt.title("Frequência dos números nos sorteios")
plt.xlabel("Número")
plt.ylabel("Frequência")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("img/frequencia_numeros.png", dpi=300)

plt.show()