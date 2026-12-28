print('==========CONTAGEM DE NÚMEROS==========')

pri = int(input('Insira o Primeiro termo: '))
r = int(input('Insira a razão: '))
termo = pri
cont = 1

while cont <= 10:
    print('{} -> '.format(termo), end='')
    termo += r
    cont += 1
print('FIM!!')