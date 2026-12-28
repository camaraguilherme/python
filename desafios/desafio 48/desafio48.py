print('==========CONTAGEM DE NÚMEROS==========')

soma = 0
cont = 0

for c in range(1,501,2):
    if c %3 == 0:
        soma = soma + c #ou soma += c
        cont = cont + 1 #ou cont += 1
print('A soma de todos os {} valores é de {}.'.format(cont, soma))