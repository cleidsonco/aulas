while True:
    n = int(input('digite um numero para calcular sua a tabuada: '))
    if n < 0:
        break
    for t in range(1, 10 + 1):
        print(f'{n} x {t} = {n * t}')
print('FIM')
