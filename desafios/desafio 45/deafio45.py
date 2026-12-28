from random import randint
from time import sleep

print('==========PEDRA, PAPEL E TESOURA==========')

itens = ('Pedra', 'Papel', 'Tesoura' )
pc = randint(0,2)

print('Escolha uma das opções abaixo:')
print('[0]Pedra')
print('[1]Papel')
print('[2]Tesoura')
esc = int(input('Sua escolha: '))
print('-=' *13)
print('PEDRA')
sleep(1)
print('PAPEL')
sleep(1)
print('E TESOURAA!!!')
sleep(1)
print('-=' *13)
print('O computador jogou {}'.format(itens[pc]))
print('O jogador jogou {}'.format(itens[esc]))
print('-=' *13)

if pc == 0: #pedra
    if esc == 0:
        print('EMPATE!')
    elif esc == 1:
        print('O Jogador Venceu!')
    elif esc == 2:
        print('O Computador Venceu!')
    else: 
        print('Jogada inválida')
elif pc == 1: #papel
    if esc == 0:
        print('O Computador Venceu!')
    elif esc == 1:
        print('EMPATE!')
    elif esc == 2:
        print('O Jogador Venceu!')
    else: 
        print('Jogada inválida')
elif pc == 2: #tesoura
    if esc == 0:
        print('O Jogador Venceu!')
    elif esc == 1:
        print('O Computador Venceu!')
    elif esc == 2:
        print('EMPATE!')
    else: 
        print('Jogada inválida')
