print('==========CONTAGEM DE NÚMEROS==========')

p = 0
s = 1
cont = 3

n= int(input('Insira quantos termos você quer mostrar: '))

print('~'*20)
print('{} -> {} -> '.format(p, s), end='')

while cont <= n:
    t = p + s
    print('{} -> '.format(t), end='')
    p = s
    s = t
    cont += 1
print('ENCERRADO')
print('~'*20)