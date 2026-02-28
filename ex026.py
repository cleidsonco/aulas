f = str(input('digite uma frase')).strip()
fa = f.count('a')
f1 = f.find('a')+1
fu = f.rfind('a')+1
print('''sua frase é {}, ela tem {} a,
seu  primeiro esta em {} e o ultimo em {}'''.format(f, fa, f1, fu))
