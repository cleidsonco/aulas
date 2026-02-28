dias = int(input('qunatos dias alugados?'))
km = float(input('quantos km rodados?'))
c = (dias*60)+(km*0.15)
print(' o total a paga é R${:.2f}'.format(c))
