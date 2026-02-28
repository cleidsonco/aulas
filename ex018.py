import math
a = float(input('digite um angulo'))
s = math.sin(math.radians(a))
c = math.cos(math.radians(a))
t = math.tan(math.radians(a))
print('o angulo de {:.1f} tem o seno de {:.2f}'.format(a, s))
print('o angulo de {:.1f} tem coseno de {:.2f}'.format(a, c))
print('o angulo de {:.1f} tem a tangente de {:.2f}'.format(a, t))
