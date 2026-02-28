from time import sleep


def contador(i, f, p):
    print(f'A contagem de {i} até {f} em {p}')
    if p < 0:
        p *= -1
    if p == 0:
        p = 1
    if i < f:
        cont = i
        while cont <= f:
            print(f'{cont}', end=' ')
            sleep(1.5)
            cont += p
        print('FIM')
    else:
        cont = i
        while cont >= f:
            print(f'{cont}', end=' ')
            sleep(1.5)
            cont -= p
        print('FIM')


contador(1, 10, 1)
contador(10, 1, 1)
p1 = int(input('digige o inicio: '))
p2 = int(input('digige o final: '))
p3 = int(input('digige o passos: '))
contador(p1, p2, p3)
