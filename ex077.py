palavras = ('aprender',
            'programar',
            'linguagem',
            'python',
            'curso',
            'gratis',
            'praticar',
            'trabalha',
            'mercado',
            'programador',
            'futuro')
for pl in palavras:
    print(f"\nNa palavra {pl} temos {len(pl)} letras e as vogais: ", end='')
    for letras in pl:
        if letras.lower() in 'aeiou':
            print(letras, end=' ')
