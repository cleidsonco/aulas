'''s = str(input('sexo[m/f]: ').upper())
while s not in 'mMfF':
    s = str(input('letra incorreta, faça novamente SEXO [F/M]:'))
print('{} sexo correto'.format(s))'''
s = str(input('sexo[m/f]: ').upper())
if s not in 'MmFf':
    print('letra incorreta, faça novamente.')
else:
    print('{} o sexo esta correto'.format(s))
while s not in 'mMfF':
    s = str(input('sexo[m/f]: ').upper())
    if s not in 'MmFf':
        print('letra incorreta, faça novamente.')
    else:
        print('{} o sexo esta correto'.format(s))
