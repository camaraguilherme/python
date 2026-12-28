print('==========COMPRAS NO MERCADO==========')

compra = float(input('Insira o valor da sua compra: '))

print('Opções de pagamento:')
print('[1] à vista em dinheiro/cheque.')
print('[2] à vista no cartão')
print('[3] Em até 2x no cartão')
print('[4] 3x ou mais no cartão')

opção = int(input('Escolha uma das opções acima: '))

op1 = compra * 90/100
op2 = compra * 95/100
op3 = compra / 2
op4 = compra * 120/100
  
if opção == 1:
    print('Sua compra ficará no valor de R${:.2f}.'.format(op1))
elif opção == 2:
    print('Sua compra ficará no valor de R${:.2f}.'.format(op2))
elif opção == 3:
    print('Sua compra será parcelada em 2x de R${:.2f}.'.format(op3))
    print('O valor final de sua compra será de R${:.2f}.'.format(compra))
elif opção == 4:
    parc = int(input('Quantas parcelas? '))
    qp = op4 / parc
    print('Sua compra ficará dividida em {}x de R${:.2f}'.format(parc, qp))
    print('O valor final de sua compra será de R${:.2f}.'.format(op4))

