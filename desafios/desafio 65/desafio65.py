print('==========CONTAGEM DE NÚMEROS==========')

p = 'Nn'
soma = qv = media = maior = menor = 0

while p in 'Nn':
    n = int(input('Digite um número: '))
    soma += n
    qv += 1
    p = str(input('Quer finalizar o programa? [S/N] ')).upper().strip()
    if qv == 1:
        maior = menor = n
    else: 
        if n > maior:
            maior = n
        if n < menor:
            menor = n
media = soma / qv
print('Você digitou {} números e a média deles é {}'.format(qv, media))
print('O maior valor é {} e o menor valor é {}'.format(maior, menor))