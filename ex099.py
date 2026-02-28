def maior():
    nu = []
    while True:
        num = int(input('digite um numero: '))
        nu.append(num)
        p = input('quero parar agora [sS]: ')
        if p in 'sS':
            break

    print(f'os valores passados foram {nu}', end=' ')
    print(f'foram digitados {len(nu)} numeros ')
    print(f'o maior numero foi {max(nu)}')
    print('fim')


maior()
