soma = 0
cont = 0
for (imp) in range(1, 500+1, 2):
    if imp % 3 == 0:
        cont = cont + 1
        soma = soma + imp

print('ao todo são {} de {} numeros'.format(soma, cont))
