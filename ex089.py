an = [[], [], []]
cont = 0
while True:
    an[0].append(str(input("digite o nome do aluno: ")))
    an[1].append(float(input("digite a nota do aluno: ")))
    an[2].append(float(input("digite a nota do aluno: ")))
    tot = an[1][cont] + an[2][cont]
    media = tot / 2
    print(f"O aluno {an[0][cont]} tomou {an[1][cont]} e {an[2][cont]} o total foi de {tot} sua media é {media}")
    parar = input("quer de mais algum aluno? ")
    if parar in "Nn":
        break
    else:
        cont += 1
print("-="* 15,"ALUNOS + NOTAS", "-=" * 15)
for c in range(cont+1):
    tot = an[1][c] + an[2][c]
    media = tot / 2
    print(f"NOME: {an[0][c]} NOTA 1: {an[1][c]} NOTA 2: {an[2][c]} TOTAL: {tot} MEDIA: {media}")
print("-="* 15,"ALUNOS APROVADOS", "-=" * 15)
aprovado = False
for lc in range(cont+1):
    tot = an[1][lc] + an[2][lc]
    media = tot / 2
    if media >= 6:
        print(f"{an[0][lc]}")
        aprovado = True
if not aprovado:
    print("nenhum alunoo foi aprovado")
print("-=" * 15, "ALUNOS EM RECUPERAÇÃO", "-=" * 15)
rec = False
for lb in range(cont + 1):
    tot = an[1][lb] + an[2][lb]
    media = tot / 2
    if 5 <= media < 6:
        print(f"{an[0][lb]}")
        rec = True
if not rec:
    print("nenhum aluno ficou em recuperação")
print("-="* 15,"ALUNOS REPROVADOS", "-=" * 15)
rep = False
for la in range(cont + 1):
    tot = an[1][la] + an[2][la]
    media = tot / 2
    if media < 5:
        print(f"{an[0][la]}")
        rep = True
if not rep:
    print("nenhum alunoo foi reprovado")
