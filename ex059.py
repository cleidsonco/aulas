v1 = int(input('primeiro valor: '))
v2 = int(input('primeiro valor: '))
op = 0
ma = 0
while op != 5:
    print('''[1] SOMA
    [2] MULTIPLICAR
    [3] MAIOR
    [4] NOVOS NUMEROS
    [5] SAIR DO PROGRAMA''')
    op = int(input('escolha uma opção: '))
    if op == 1:
        soma = v1 + v2
        print(' a soma de {} e de {} é {}'.format(v1, v2, soma))
    elif op == 2:
        mu = v1 * v2
        print(' a multiplicação de {} x {} é {}'.format(v1, v2, mu))
    elif op == 3:
        if v1 > v2:
            ma = v1
        else:
            ma = v2
        print(' o maior  entre {} e {} é {}'.format(v1, v2, ma))

    elif op == 4:
        print('informe os numero de novo')
        v1 = int(input('primeiro valor: '))
        v2 = int(input('primeiro valor: '))
    elif op == 5:
        print('finalizando.....')
    else:
        print('opção invalida')
print('fim do programa')
