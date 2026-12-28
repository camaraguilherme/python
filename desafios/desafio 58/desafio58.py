from random import randint

print('==========CONTAGEM DE NÚMEROS==========')

pc = randint(0, 10)
tent = 0

print('-=-' * 20)
print('Tente me vencer digitando um número que eu pensei')
print('-=-' * 20)

acertou = False
tent = 0

while not acertou:
    num = int(input('Digite o seu palpite: '))
    tent += 1
    if num == pc:
        if tent == 1:
            print('UAU! Você acertou de primeira')
        elif tent == 2:
            print('PARABÉNS! Você foi muito rápido. Na próxima, tente melhorar seu recorde de {}' \
                ' tentativas.'.format(tent))
        elif tent == 3:
            print('PARABÉNS! Você foi muito rápido. Na próxima, tente melhorar seu recorde de {}' \
                ' tentativas.'.format(tent))
        else:
            print('Você precisou de {} tentativas, melhore na próxima'.format(tent))
    else:
        if num < pc:
            print('Maior... Digite novamente ')
        elif num > pc: 
            print('Menor... Digite novamente')

