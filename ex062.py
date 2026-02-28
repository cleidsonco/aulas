print('-=' * 10)
print('gerador de pa'.upper())
print('-=' * 10)
p1 = int(input('PRIMEIRO TERMO: '))
r = int(input('RAZÃO:'))
t = p1
c = 1
total = 0
pn = 10
print('-=' * 10)
while pn != 0:
    total = total + pn
    while c <= total:
        print('{} -> '.format(t), end='')
        t += r
        c += 1
    print('pausa!')
    pn = int(input('QUANTOS TERMOS A MAIS VOCÊ QUER: '))
print('FIM!')
print('foram usados {} termos nessa pa'.format(total))
