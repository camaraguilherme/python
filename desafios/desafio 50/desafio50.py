print('==========CONTAGEM DE NÚMEROS==========')

soma = 0
cont = 0
for c in range(1, 7):
    val = int(input('Digite {} valor: '.format(c)))
    if c % 2 == 0:
        soma += val
        cont += 1
print('Você digitou {} números pares e a soma deles é igual a {}'.format(cont, soma))
