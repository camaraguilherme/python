print('==========NOMEANDO TRIÂNGULOS==========')

l1 = int(input('Informe o primeiro lado do triângulo: '))
l2 = int(input('Informe o segundo lado do triângulo: '))
l3 = int(input('Informe o terceiro lado do triângulo: '))

esc = 'ESCALENO'
iso = 'ISÓSCELES'
equi = 'EQUILÁTERO'

cor = {'Dark blue': '\033[1;36;43m',
       'Orange': '\033[1;35;43m',
       'Green': '\033[1;32;43m',
       'Clean': '\033[m'}

if l1 != l2 and l2 != l3 and l3 != l1:
    print('Os lados {}, {} e {} formam um triângulo {}{}{}!.'.format(l1, l2, l3, cor['Dark blue'], esc, cor['Clean']))
elif l1 == l2 and l2 == l3 and l3 == l1:
    print('Os lados {}, {} e {} formam um triângulo {}{}{}!.'.format(l1, l2, l3, cor['Orange'], equi, cor['Clean']))
else:
    print('Os lados {}, {} e {} formam um triângulo {}{}{}!.'.format(l1, l2, l3, cor['Green'], iso, cor['Clean']))