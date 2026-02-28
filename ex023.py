n = int(input('escolha um numero'))
u = n // 1 % 10
d = n // 10 % 10
c = n // 100 % 10
m = n // 1000 % 10
print('''o numero tem: {} , 
 sua unidade é {}, dezena {}, centena 
 {} e milhar {} '''.format(n, u, d, c, m))
