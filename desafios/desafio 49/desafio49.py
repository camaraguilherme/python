print('==========CONTAGEM DE NÚMEROS==========')

num = int(input('Insira um número para ver sua tabuada: '))

print('A tabuada do número inserido é: ')
for c in range(1,11):
    print('{} x {:2} = {}'.format(num, c, num*c))
