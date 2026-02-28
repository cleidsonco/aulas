s = c = 0
n = 0
while True:
    n = int(input('digite um numero: '))
    if n == 999:
        break
    c += 1
    s += n
print(f'você digitou {c} e a soma total dos numros foi {s}')
