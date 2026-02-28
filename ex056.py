si = 0
mi = 0
hv = 0
nv = ''
m20 = 0
for p in range(1,5):
    print('----{}° pessoa -----'.format(p))
    n = str(input('nome: '))
    sx = str(input('sexo [M/F]: '))
    i = int(input('idade: '))
    si += i
    if p == 1 and sx in 'Mm':
        hv = i
        nv = n
    if sx in 'Mm' and i > hv:
        hv = i 
        nv = n
    if sx in 'Ff' and i < 20:
        m20 += 1
mi = si / 4
print(' a media de idade das quatro pessoas é {}'.format(mi))
print('o homem mais velho tem {} e seu nome é {}'.format(hv, nv))
print('e tem {} mulheres com menos de 20 anos'.format(m20))
