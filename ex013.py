s = float(input('qual é seu salario?'))
a = float(input('quanto pocento de aumento?'))
sa = s + (s*a/100)
print('seu salario era {:.2f}R$ agora depois do aumento ficara {:.2f}R$'.format(s,sa))
