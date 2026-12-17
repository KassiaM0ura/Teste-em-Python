matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
soma_pares = maior_segunda = soma_coluna = 0


for linha in range(0, 3):
    for coluna in range(0, 3):
        matriz[linha][coluna] = int(input(f'Digite um valor para [{linha}, {coluna}]: '))

print('-=' * 30)

for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
        if matriz[linha][coluna] % 2 == 0:
            soma_pares += matriz[linha][coluna]
    print()

print('-=' * 30)

for linha in range(0, 3):
    soma_coluna += matriz[linha][2]


for coluna in range(0, 3):
    if coluna == 0 or matriz[1][coluna] > maior_segunda:
        maior_segunda = matriz[1][coluna]

print(f'A soma dos valores pares é {soma_pares}.')
print(f'A soma dos valores da terceira coluna é {soma_coluna}.')
print(f'O maior valor da segunda linha é {maior_segunda}.')
