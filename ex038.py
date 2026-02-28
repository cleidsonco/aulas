a = int(input('escolha um numero '))
b = int(input('escolha um numero '))
c = int(input('escolha um numero '))
mn = int(a < b and a < c)
if b < a and b < c:
    mn = b
elif c < a and c < b:
    mn = c
ma = int(a > b and a > c)
if b > a and b > c:
    ma = b
elif c > a and c > b:
    ma = c
    print(''' o maior numero é {}
 o menor é {}'''.format(ma, mn))
elif a == b == c:
    print('são todos iguais')
