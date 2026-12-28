print('==========CONTAGEM DE NÚMEROS==========')

a1 = int(input('Insira o primeiro termo da PA: '))
r = int(input('Insira a razão da PA: '))
qu = int(input('Insira a quantidade de termos da PA: '))
an = a1 + (qu - 1) * r

print('Os termos da PA são: ')

for c in range(a1 , an, r):
    print(c, end=' -> ')
print('Fim da PA')