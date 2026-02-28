a = int(input('escolha um numero '))
b = int(input('escolha um numero '))
c = int(input('escolha um numero '))
mn = a
if b < a and b < c:
    mn = b
if c < a and c < b:
    mn = c
    print('o menor é {}'.format(mn))
ma = a
if b > a and b > c:
    ma = b
if c > a and c > b:
    ma = c
    print('o maior é {}'.format(ma))
if a == b == c:
    print('são os mesmos numeros')
