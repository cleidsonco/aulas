n = 0
s = 0
for c in range(0, 6):
    num = int(input('escolha um numero: '))
    if num % 2 == 0:
        s += num
        n += 1
print('seu numero é {} soma é {} '.format(n, s))
