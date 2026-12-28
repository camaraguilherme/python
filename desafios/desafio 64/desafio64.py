from time import sleep
print('==========CONTAGEM DE NÚMEROS==========')

d = num = soma = 0


print('~'*20)
d = int(input('Digite um número (999 para parar o programa): '))

while d != 999:
    num += 1 
    soma += d
    d = int(input('Digite um número (999 para finalizar o programa): '))

print('~'*20)
print('FINALIZANDO...')
sleep(3)
print('Programa finalizado com sucesso! Você digitou {} números, a soma deles é {}'.format(num, soma))
print('~'*20)