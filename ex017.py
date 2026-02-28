import math
n1 = float(input('coprimento de um cateto oposto '))
n2 = float(input('comprimento de cateto adjacente '))
r = math.hypot(n1, n2)
print(' o comprimento de um cateto oposto é {} e do adjacente é {} formando {:.2f} '.format(n1, n2, r))
