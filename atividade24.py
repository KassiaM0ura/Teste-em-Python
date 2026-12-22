time = []
jogador = {}
partidas = []

while True:
    jogador.clear()
    partidas.clear()

    jogador['nome'] = input('Nome do jogador: ').strip()
    tot = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))

    for c in range(tot):
        partidas.append(int(input(f'  Quantos gols na partida {c + 1}? ')))

    jogador['gols'] = partidas[:]
    jogador['total'] = sum(partidas)
    time.append(jogador.copy())

    while True:
        resp = input('Quer continuar? [S/N] ').strip().upper()
        if resp in 'SN':
            break
        print('ERRO! Responda apenas S ou N.')
    if resp == 'N':
        break

print('-=' * 30)
print(f'{"cod":<4} {"nome":<15} {"gols":<20} {"total":>6}')
print('-' * 60)
for i, j in enumerate(time):
    print(f'{i:<4} {j["nome"]:<15} {str(j["gols"]):<20} {j["total"]:>6}')

while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar) '))
    if busca == 999:
        break
    if busca < 0 or busca >= len(time):
        print(f'ERRO! Não existe jogador com código {busca}.')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {time[busca]["nome"]}:')
        for i, g in enumerate(time[busca]['gols']):
            print(f'    No jogo {i + 1} fez {g} gols.')
print('<< VOLTE SEMPRE >>')
