import random

#Entradas
cotacao = float(input('Cotação atual do dolar: '))

#Processamentos
variacao = random.uniform(-0.015, 0.015)
nova_cotacao = cotacao * (1+ variacao)

#Saidas
print(f'Variação simulada: {variacao:.3%}')
print(f'Nova cotação: R$ {nova_cotacao:.4f}')