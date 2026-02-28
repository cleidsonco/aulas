print('gerador de PA'.upper())
print('-=' * 10)
p1 = int(input('primeiro termo: '.upper()))
r = int(input('razão: '.upper()))
t = p1
c = 1
print('-=' * 10)
while c <= 10:
    print('{} -> '.format(t), end='')
    t += r
    c += 1
print('FIM! DA PA')
