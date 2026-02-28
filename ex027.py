n = str(input('digite seu nome completo ')).strip()
np = n.split()
nu = (n.split()[-1])
print('''seu nome é {}, 
      seu primeiro nome é {}
      e o ultimo nome é {}'''.format(n, np[0], nu))
