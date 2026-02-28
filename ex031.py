p = float(input('quantos km serão sua viagem?'))
km = p * 0.50
akm = p * 0.45
if p <= 201:
    print('o total da viagem sera de R$ {:.2f}'.format(km))
else:
    print('o valor será de R$ {:.2f}'.format(akm))
