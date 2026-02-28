b = int(input('par ou impar? escolha um numero para descobrir '))
p = b % 2
if p == 0:
    print('{} é par'.format(b))
else:
    print('{} é impar'.format(b))
