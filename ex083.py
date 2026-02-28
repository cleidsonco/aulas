ex = input("digite ua explessão: ")
p = []
for sim in ex:
    if sim == "(":
        p.append("(")
    elif sim == ")":
        if len(p) > 0:
            p.pop()
        else:
            p.append(")")
            break
if len(p) == 0:
    print("sua expressão está valida!")
else:
    print("sua expressão está errada!")
