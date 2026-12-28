from time import sleep

print('==========CONTAGEM DE NÚMEROS==========')

n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))
print('-=-' * 20)

soma = n1 + n2
multi = n1 * n2
op = 0

while op != 5:
    print('''      [1] Somar
      [2] Multiplicar 
      [3] Mostrar o maior 
      [4] Inserir novos números 
      [5] Fechar''')
    op = int(input('>>>>>> Insira a opção: '))
    if op == 1:
        print('-=-' * 20)
        print('PENSANDO...')
        sleep(2)
        print('A soma {} + {} = {}'.format(n1, n2, soma))
        print('-=-' * 20)
    elif op == 2:
        print('-=-' * 20)
        print('PENSANDO...')
        sleep(1.2)
        print('A multiplicação {} x {} = {}'.format(n1, n2, multi))
        print('-=-' * 20)
    elif op == 3:
        print('-=-' * 20)
        print('PENSANDO...')
        sleep(1.2)
        if n1 < n2:
            print('O número {} é maior que o número {}.'.format(n2, n1))
        elif n1 > n2: 
            print('O número {} é maior que o número {}.'.format(n1, n2))
        else: 
            print('Os números {} e {} são iguais.'.format(n1, n2))
        print('-=-' * 20)
    elif op == 4:
        print('-=-' * 20)
        print('PENSANDO...')
        sleep(1.2)
        n1 = int(input('Primeiro valor: '))
        n2 = int(input('Segundo valor: '))
        print('-=-' * 20)
    elif op > 5 or op == 0:
        print('-=-' * 20)
        print('Opção inválida... Tente novamente')
        print('-=-' * 20)
print('-=-' * 20)
print('Finalizando...')
sleep(3)
print('Programa finalizado!')
print('-=-' * 20)




