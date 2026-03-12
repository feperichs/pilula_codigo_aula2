import math

#Entradas
assinantes = int(input ('Assinantes atuais: '))
mensalidade = float(input('Valor da mensalidade: '))
taxa = float(input ('Taxa de crecimento mensal (%): '))/100
meses = int(input ('Meses de projeção: '))

#Processamento
assinantes_finais = assinantes * math.pow((1+taxa), meses)
receita_final = assinantes_finais * mensalidade

#Saida
print(f'Assinantes estimados: {assinantes_finais:.0f}')
print(f'Receita mensal estimada R$: {receita_final:.2f}')