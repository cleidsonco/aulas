s = float(input('quanto é o salario '))
if s <= 1250.50:
    print('o seu salario era de R${:.2f} será de R${:.2f}'.format(s, s + (s * 15/100)))
else:
    print('o seu salario era de R${:.2f} será de R${:.2f}'.format(s, s + (s * 10/100)))
