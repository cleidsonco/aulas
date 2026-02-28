n = input("qual é o seu nome ")
a = int(input("qual sua idade "))
idade = a
if idade <= 9:
    print("{} você tem {} então você é classificado como mirim".format(n, a))
elif idade <= 14:
    print("{} você tem {} então você é classificado como infantil".format(n, a))
elif idade <= 19:
    print("{} você tem {} então você é classificado como junior".format(n, a))
elif idade <= 25:
    print("{} você tem {} então você é classificado como senior".format(n, a))
elif idade > 25:
        print("{} você tem {} então você é classificado como master".format(n, a))
