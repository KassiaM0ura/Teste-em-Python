boletim = []

while True:
    nome = input('Nome: ').strip()
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2
    boletim.append([nome, [nota1, nota2], media])

    resp = input('Quer continuar? [S/N] ').strip().upper()
    if resp == 'N':
        break

print('-=' * 15)
print('{:<4}{:<12}{:>8}'.format('No.', 'NOME', 'MÉDIA'))
print('-' * 28)

for i, aluno in enumerate(boletim):
    print('{:<4}{:<12}{:>8.1f}'.format(i, aluno[0], aluno[2]))

while True:
    print('-' * 28)
    opc = int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if opc == 999:
        print('FINALIZANDO...')
        break
    if 0 <= opc < len(boletim):
        print('Notas de {} são {}'.format(boletim[opc][0], boletim[opc][1]))
    else:
        print('Índice inválido. Tente novamente.')
