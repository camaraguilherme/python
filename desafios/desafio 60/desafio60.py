print('==========CONTAGEM DE NÚMEROS==========')

i = int(input('Digite um número para calcular seu fatorial: '))
n = i
f = 1

print('O fatorial {}! = '.format(i), end='')
while n > 0:
    print('{}'.format(n), end ='')
    print(' x ' if n > 1 else ' = ', end='')
    f *= n
    n -= 1
print('{}'.format(f))

