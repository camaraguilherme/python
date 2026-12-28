from datetime import date
print('==========CONTAGEM DE NÚMEROS==========')

atual = date.today().year
ma = 0
me = 0

for c in range(1,8):
    ano = int(input('Insira o ano em que a pessoa {} nasceu: '.format(c)))
    idade = atual - ano
    if idade <= 18:
        me += 1
    else:
        ma += 1     
print('{} são menores de idade'.format(me))
print('{} são maiores de idade'.format(ma))