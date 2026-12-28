print('==========CONTAGEM DE NÚMEROS==========')

soma = 0
maior = 0
menor = 0
mih = 0
nhm = ''
tm20 = 0

for c in range(1, 6):
    print('----- {}ª PESSOA -----'.format(c))
    n = str(input('Nome: ')).strip()
    i = int(input('Idade: '))
    s = str(input('Sexo [M/F]: ')).strip()
    soma = soma + i
    media = soma / 5
    if c == 1 and s in 'Mm':
        mih = i
        nhm = n
    if s in 'Mm' and i > mih:
        mih = i
        nhm = n
    if s in 'Ff' and i < 20:
        tm20 += 1

print('A média de todas as idades é igual a {}.'.format(media))
print('O homem mais velho desse grupo é o {} com {} anos'.format(nhm, mih))
print('{} mulheres possuem idade menor que 20 anos.'.format(tm20) )

