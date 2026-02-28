print("=-=-=-" * 5, 'Seja bem vindo ao 3° mundo de python', "=-=-=-" * 5)
n = ('zero', 'primeiro', 'segundo', 'teceiro', 'quarto', 'quinto', 'sexto', 'setimo', 'oitavo', 'nono', 'decimo',
     'decimo primeiro', 'decimo segundo', 'decimo teceiro', 'decimo quarto', 'decimo quinto', 'decimo sexto',
      'decimo setimo', 'decimo oitavo', 'decimo nono', 'vigesimo')
while True:
    en = int(input('escreva um numero de 0 a 20: '))
    if en <= 20:
        print(f' {en}° por extenso é {n[en]}')
    else:
        print('numero invalido')
    sn = input('quer continuar?[S/N] ').upper()
    if sn != 'S':
        break
