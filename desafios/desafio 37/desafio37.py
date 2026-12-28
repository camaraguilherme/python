print('==========BASE DE CONVERSÃO==========')

num = int(input('Digite um número inteiro: '))
print('''Escolha uma das opções abaixo para realizar a conversão:
[1] BINÁRIO
[2] OCTAL
[3] HEXADECIMAL''')

op = int(input('Sua opção:'))
cor = {'Red': '\033[1;31m',
       'Limpar': '\033[m'}
msg = 'Opção inválida, tente novamente!'

if op == 1: 
    print('{} convertido para BINÁRIO é igual a {}' .format(num, bin(num)))
elif op == 2:
    print('{} convertido para OCTAL é igual a {}' .format(num, oct(num)))
elif op == 3:
    print('{} convertido para HEXADECIMAL é igual a {}' .format(num, hex(num)))
else:
    print('{}{}{}'.format(cor['Red'], msg, cor['Limpar']))