s = float(input('quanto é seu salario? '))
i = float(input('quanl é o valor do imprestimo? '))
a = int(input('em quantos anos você podera paga? '))
av = a * 12
p = (s * av) * 30/100
if i >= p:
    print('seu imprestimo foi negado')
else:
    print('seu imprestimo foi aprovado ')
