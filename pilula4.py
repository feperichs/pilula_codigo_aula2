import statistics as st

#Entradas
lote1 = int(input('Produção Lote 01: '))
lote2 = int(input('Produção Lote 02: '))
lote3 = int(input('Produção Lote 03: '))

#Processamento
media = st.mean( (lote1,lote2,lote3) )
desvio = st.stdev( (lote1,lote2,lote3) )


#Saida
print (f'Media: {media:.2f}')
print (f'Desvio padrão: {desvio:.2f}')