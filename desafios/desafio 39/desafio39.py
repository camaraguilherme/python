print('==========ALISTAMENTO MILITAR==========')

nas = int(input('Informe o ano que você nasceu: '))
idade = 2026 - nas
alist = 18 - idade
alist2 = idade - 18
ano = 2026 + idade

print('Quem nasceu em {} tem {} anos em 2026.'.format(nas, idade))

if idade < 18:
    print('Ainda faltam {} anos para você se alistar no serviço militar.' .format(alist))
    print('Seu alistamento deverá ser feito em {}' .format(ano))
elif idade == 18:
    print('Você deve se apresentar imediatamente a uma junta militar para se alistar.')
elif idade > 18:
    print('Você já deveria ter se apresentado há {} anos.' .format(alist2))