c = s = 0
n = int(input('digite um numero: '))
while n != 999:
    s += n
    c += 1
    n = int(input('digite um numero: '))
print('fim do programa',end='')
print('você digitou {} e a soma entre eles é {}'.format(c, s))
