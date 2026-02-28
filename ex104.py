def leiaint(numero):
    while True:
        nu = input(numero)
        if nu.isnumeric():
            return int(nu)
        else:
            print('ERRO!. Digite um numero valido')


n = leiaint('digite um numero: ')
print(f'você digitou {n}')

