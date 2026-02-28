from random import randint
from time import sleep
print('hello world caraio!!!!!!')


def sort(lista):
    for co in range(0, 5):
        lista.append(randint(1, 10))
    print(f'sorteando 5 valores: {numeros}')
    sleep(0.5)



def somp(lista):
    s = 0
    for v in lista:
        if v % 2 == 0:
            s += v
    print(f' de {numeros} a soma dos valores pares são {s}')
    sleep(0.5)


numeros = []
sort(numeros)
somp(numeros)
print('FIM!')

print('100° exercio concluido com sucesso!')