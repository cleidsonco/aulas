from random import randint
ia = randint (0, 100)
print('pense em um numero')
gamer = int(input('em que numero você pensou?'))
if gamer == ia:
    print('parabens!!!')
else:
    print('não foi dessa vez o numero certo era {}'.format(ia))
