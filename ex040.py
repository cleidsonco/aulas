nota1 = float(input("qual foi sua nota na primeira unidade? "))
nota2 = float(input("qual foi sua nota na segunda unidade?"))
nota3 = float(input("qual foi sua nota na terceira unidade? "))
mediatotal = nota1 + nota2 + nota3
media = mediatotal/3
if media < 7:
    print("sua media é {:.2f} então você está de recuperação".format(media))
if media < 6:
    print("sua media é {:.2f} então você reprovou".format(media))
if media >= 7:
    print("sua media é {:.2f} então você passou".format(media))
print("sua nota total é {:.2f} ".format(mediatotal))
