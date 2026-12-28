print('==========CONTAGEM DE NÚMEROS==========')

sexo = input('Insira seu Sexo [M/F]: ').strip().upper()

while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Informe o seu sexo novamente: '))
print('Muito obrigado!')