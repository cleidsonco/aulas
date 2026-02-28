print('-=' * 10)
print('10 TERMOS DE UMA PA')
print('-=' * 10)
p1 = int(input('Primeioro termo: '))
r = int(input('razão: '))
d = p1 + (10 - 1) * r
for pa in range(p1, d + r, r):
    print(pa, end='  -> ')
print('FIM!')