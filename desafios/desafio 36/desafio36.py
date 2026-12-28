print('==========APROVAÇÃO DE EMPRÉSTIMOS==========')

c = float(input('Qual o valor da casa? '))
sal = float(input('Qual é o seu salário? '))
a = int(input('Em quantos anos você pretende pagar? '))

p = sal * 30/100
m = c/(a*12)
cor = { 'Red': '\033[1;31m',
        'Green': '\033[1;32m',
        'Limpar': '\033[m'}
aprov = 'APROVADO'
neg = 'NEGADO'

print('Para pagar uma casa no valor de {} em {} anos, ' .format(c, a), end='')
print('a prestação será de {}.' .format(m))

if m <= p:
    print('Empréstimo {}{}{}!' .format(cor['Green'], aprov, cor['Limpar']))
elif m > p:
    print('Empréstimo {}{}{}!' .format(cor['Red'], neg, cor['Limpar']))