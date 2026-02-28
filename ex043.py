p = float(input("qual é o seu peso? "))
a = float(input("qual é sua altura? "))
i = float(input("qual é sua idade? "))
imc = p / (a ** 2)
if imc < 18.5:
    print('seu IMC é de {:.1f}% você esta classificado como abaixo do seu peso ideal se allimente direito!'.format(imc))
elif 18.5 <= imc < 25:
    print('seu IMC é de {:.1f}% você esta classificado com o seu peso ideal continue assim! '.format(imc))
elif 26 <= imc < 30:
    print('seu IMC é de {:.1f}% você esta classificado como acima do seu peso, vamos treinar? '.format(imc))
elif 31 <= imc < 39:
    print('seu IMC é de {:.1f}% você esta classificado como obeso, comece a se cuida o mais rapido que puder! '
          .format(imc))
elif imc >= 40:
    print('seu IMC é de {:.1f}% você esta classificado como obeso morbido, você precisa de ajudar urgente! '
          .format(imc))
