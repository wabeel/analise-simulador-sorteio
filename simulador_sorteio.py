import random
import pandas as pd

# FUNCAO PARA GERAR SORTEIOS DE 6 NUMEROS INTEIROS ENTRE 1 E 60 
def gerar_sorteios(quantidade_sorteios):   
    todos_sorteios = []

# LOOP PARA GERAR A QUANTIDADE DE SORTEIOS DESEJADA
    while len(todos_sorteios) < quantidade_sorteios:
        sorteio = []

# SORTEAR UM NUMERO ENTRE 1 E 60 E VERIFICAR SE JÁ FOI SORTEADO
        while len(sorteio) < 6:   
            numero = random.randint(1, 60)

            if numero not in sorteio:
                sorteio.append(numero)
# ORDENAR OS NUMEROS SORTEADOS E ADICIONAR AO ARRAY DE SORTEIOS
        sorteio.sort()
        todos_sorteios.append(sorteio)

    return todos_sorteios