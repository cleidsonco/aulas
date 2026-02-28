v = float(input('quantos km/h você estava andando?'))
m = 7 * (v - 80)
if v == 80:
    print('você esta no limite desacelere')
if v >=81:
    print('você estava correndo muito, sua multa vai ser de R$ {:.2f}.'.format(m))
if v <=79:
    print('você esta na velocidade certa, continue assim')
