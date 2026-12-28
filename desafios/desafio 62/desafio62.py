print('==========CONTAGEM DE NÚMEROS==========')

pa = int(input('Insira o primeiro termo da PA: '))
r = int(input('Insira a razão da PA: '))
termo = pa
cond = 1
mais = 10
total = 0

while mais != 0:
    total += mais
    while cond <= total:
        print('{} -> '.format(termo), end='')
        termo += r
        cond += 1
    print('PAUSA')
    mais = int(input('Você gostaria de mais quantos termos? '))
print('Fim da progressão, você viu {} termos dessa PA.'.format(total))

