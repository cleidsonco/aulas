def leiaint(numero):
    while True:
        try:
            nu = int(input(numero))

        except(ValueError, TypeError):
            print('ERRO!. Digite um numero Valido')
            continue
        else:
            return nu


def leiafloat(numero):
    while True:
        try:
            nu = float(input(numero))

        except(ValueError, TypeError):
            print('ERRO!. Digite um numero REAL')
            continue
        else:
            return nu


n = leiaint('digite um inteiro: ')
n2 = leiafloat('digite um real: ')

print(f'você digitou {n} inteiro e {n2} real')
