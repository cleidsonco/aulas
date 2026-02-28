print('-=' * 8)
print('seja bem-vindo'.upper())
print('-=' * 8)
print('o caixa possui cédulas de R$50, R$20, R$10 e R$1.')
print('-=' * 25)
v = int(input('quanto você quer sacar: R$'))
t = v
d = 200
td = 0
while True:
    if t >= d:
        t -= d
        td += 1
    else:
        if td > 0:
            print(f'o total de {td} cedulas de R${d}')
        if d == 200:
            d = 100
        elif d == 100:
            d = 50
        elif d == 50:
            d = 20
        elif d == 20:
            d = 10
        elif d == 10:
            d = 5
        elif d == 5:
            d = 2
        elif d == 2:
            d = 1
        td = 0
        if t == 0:
            break
print('volte sempre que precisar.')
