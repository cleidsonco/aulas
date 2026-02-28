def area():
    a = float(input('quanto de lagura? '))
    b = float(input('quanto de comprimento? '))
    cl = a * b
    print(f'Com {a} de largura e {b} de comprimento tem uma area de {cl} no total')


area()


def area2(larg, comp):
    area1 = larg * comp
    print(f'Com a lagura de {larg} m X {comp} m de comprimento, possui uma area de {area1} m')


def linha():
    print('-=' * 30)


linha()
print('CALCULA AREA!')
linha()
l = float(input('quanto de lagura? '))
c = float(input('quanto de comprimento? '))
area2(l, c)
