print('==========Média de Notas==========')

n1 = float(input('Informe sua primeira nota: '))
n2 = float(input('Informe sua segunda nota: '))

mf = (n1 + n2)/2

cor = {'Yellow': '\033[1;33m',
       'Light blue': '\033[1;36m',
       'Limpar': '\033[m',
       'Purple': '\033[1;35m'}

aprov = 'APROVADO'
rep = 'REPROVADO'

print('Sua média final é {}{}{}.' .format(cor['Purple'], mf, cor['Limpar']))

if mf >= 6:
    print('PARABÉNS!! Você foi {}{}{}!' .format(cor['Light blue'], aprov, cor['Limpar']))
elif mf < 6:
    print('infelizmente você foi {}{}{}!' .format(cor['Yellow'], rep, cor['Limpar']))