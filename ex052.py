np = int(input('digite um numero: '))
t = 0
for c in range(1, np + 1):
    if np % c == 0:
        print('\033[34m', end='')
        t += 1
    else:
        print('\033[33m', end='')
    print('{} '.format(c), end='')
print('\n\033[mo numero {} foi dividido {} vezes'.format(np, t))
if t == 2:
    print('ele é primo')
else:
    print('ele não é primo')
