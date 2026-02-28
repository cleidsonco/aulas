p = float(input('quanto custou seu produto?'))
d = float(input('quanto é o desconto?'))
pd = p-(p*d/100)
print('seu produto que custa {:.2f}R$ vai fica por {:.2f}R$ com o desconto'.format(p,pd))
