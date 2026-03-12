import datetime

#Entradas
data_compra = input ('Digite a data da compra d/m/aaaa: ')
meses = int(input('Prazo de garantia: '))

#Processamentos
data_inicial = datetime.datetime.strptime(data_compra, '%d/%m/%Y')
data_final = data_inicial + datetime.timedelta(days=meses * 30)

#Saidas
print(f'Garantia válida até {data_final.strftime('%d/%m/%Y')}')
print(f'Dia da semana: {data_final.strftime('%A')} ')