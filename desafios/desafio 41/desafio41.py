from datetime import date
print('==========CATEGORIA DE NADADORES==========')

atual = date.today().year
nome = input('Informe seu nome: ')
nasc = int(input('Informe o ano que você nasceu: '))

idade = atual - nasc

cor = {'Light blue': '\033[1;36m',
       'Green': '\033[1;32m',
       'Yellow': '\033[1;33m',
       'Purple': '\033[1;35m',
       'Red': '\033[1;31m',
       'Limpar': '\033[m'}

mi = 'MIRIM'
inf = 'INFANTIL'
jun = 'JÚNIOR'
sen = 'SÊNIOR'
mas = 'MASTER'

print('Olá, {}! você tem {} anos.' .format(nome, idade))
if idade <= 9:
    print('Sua categoria é a {}{}{}' .format(cor['Light blue'], mi, cor['Limpar']))
elif idade <= 14:
    print('Sua categoria é a {}{}{}'.format(cor['Green'], inf, cor['Limpar']))
elif idade <= 19:
    print('Sua categoria é a {}{}{}' .format(cor['Yellow'], jun, cor['Limpar']))
elif idade <= 25:
    print('Sua categoria é a {}{}{}' .format(cor['Purple'], sen, cor['Limpar']))
else:
    print('Sua categoria é a {}{}{}' .format(cor['Red'], mas, cor['Limpar']))