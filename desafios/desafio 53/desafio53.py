print('==========CONTAGEM DE NÚMEROS==========')

frase = str(input('Insira uma frase/palavra: ')).strip().upper()
pal = frase.split()
ju = ''.join(pal)
inv = ''

for c in range(len(ju) -1, -1, -1):
    inv += ju[c]
print('A palavra inserida ao contrário é: {}'.format(inv))
if inv == ju:
    print('A palavra inserida é um PALÍNDROMO')
else:
    print('A palavra inserida é um NAO PALÍNDROMO')