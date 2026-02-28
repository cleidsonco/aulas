sn = 'S'
s = q = m = ma = mn = 0
while sn in 'Ss':
    num = int(input('digite um numero: '))
    s += num
    q += 1
    if q == 1:
        ma = mn = num
    else:
        if num > ma:
            ma = num
        if num < mn:
            mn = num
    sn = str(input('quer continuar [S/N]: ')).upper()
m = s / q
print('você digtou {} numeros sua soma é {} e sua media é {:.2f} e o menor numero é {} e o maior é {}'
      .format(q, s, m, mn, ma))
