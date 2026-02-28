import random
a1 = input('nome de um aluno ')
a2 = input('nome de um aluno ')
a3 = input('nome de um aluno ')
a4 = input('nome de um aluno ')
l = [a1, a2, a3, a4]
e = random.choice(l)
print(' o aluno escolhido foi {}'. format(e))
