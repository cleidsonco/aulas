def factorial(n, show=False):
    '''
    calcula o fatorial de um numero!
    :param n:O numero
    :param show:O calculo(Opcional)
    :return:A resposta
    '''
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(f'{c} X ', end='')
        f *= c
    return f


rt = int(input('digite um numero: '))
p = input('quer a conta? ')
r = factorial(rt, show=(p == 's'))

print(r)
print('fim'.upper())
help(factorial )