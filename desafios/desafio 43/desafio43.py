print('==========CALCULANDO O IMC==========')

peso = float(input('Insira seu peso em KG: '))
altura = float(input('Insira sua altura em metros: '))

cor = {'Yellow': '\033[1;33m',
       'Green': '\033[1;32m',
       'Dark Blue': '\033[1;34m',
       'Purple': '\033[1;35m',
       'Light Blue': '\033[1;3',
       'Red': '\033[1;31m',
       'Clean': '\033[m'}

imc = peso / (altura**2)

print('O IMC dessa pessoa é {}.'.format(imc))

if imc < 18.5: 
    print('Você está na faixa de {}MAGREZA{}!'.format(cor['Yellow'], cor['Clean']))
elif 18.5 <= imc <= 24.9:
    print('Você está na faixa de {}PESO NORMAL{}!'.format(cor['Green'], cor['Clean']))
elif 25 <= imc <= 29.9:
    print('Você está na faixa de {}SOBREPESO{}!'.format(cor['Light Blue'], cor['Clean']))
elif 30 <= imc <= 34.9:
    print('Você está na faixa de {}OBESIDADE GRAU 1{}!'.format(cor['Dark Blue'], cor['Clean']))
elif 35 <= imc <= 39.9:
    print('Você está na faixa de {}OBESIDADE GRAU 2{}!'.format(cor['Purple'], cor['Clean']))
elif imc >= 40:
    print('Você está na faixa de {}OBESIDADE GRAU 3{}!'.format(cor['Red'], cor['Clean']))