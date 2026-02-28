matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
totp = maid = st = 0
for i in range(0, 3):
    for c in range(0, 3):
        matriz[i][c] = int(input(f"digite um valor para {i}, {c} "))
for i in range(0, 3):
    for c in range(0, 3):
        print(f"[{matriz[i][c]:^5}]", end=' ')
        if matriz[i][c] % 2 == 0:
            totp += matriz[i][c]
    print()
print(f"a soma dos valores pares são {totp}")
for i in range(0, 3):
    st += matriz[i][2]
print(f"a soma da terceira coluna é {st}")
for c in range(0, 3):
    if c == 0:
        maid = matriz[1][c]
    elif matriz[1][c] > maid:
        maid = matriz[1][c]
print(f"o maior valor da segunda coluna foi {maid}")
