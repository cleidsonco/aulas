aluno = {
    'nome': str(input('Nome do aluno: ')),
    'media': float(input('Média do aluno: '))
}

if aluno['media'] >= 6:
    print(f"o aluno {aluno['nome']} tem nota {aluno['media']} é ele foi aprovado")
elif 5 < aluno['media'] <= 5.9:
    print(f"o aluno {aluno['nome']} tem nota {aluno['media']} é ele foi para recuperação")
elif aluno['media'] <= 4.9:
    print(f"o aluno {aluno['nome']} tem nota {aluno['media']} é ele foi para reprovado")
