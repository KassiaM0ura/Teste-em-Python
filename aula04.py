valores=[]
#valores.append(5)
#valores.append(9)
#valores.append(4)

for cont in range(1,5):
    valores.append(int(input("Digite um valo:")))


for c, v in enumerate(valores):
    print(f"Na posição {c} encontrei o valor {v}!")
print("Cheguei ao final da lista") 



aluno = dict()

aluno['nome'] = str(input('Nome: '))
aluno['média'] = float(input('Média de {}: '.format(aluno['nome'])))

if aluno['média'] >= 7:
    aluno['situação'] = 'Aprovado'
elif 5 <= aluno['média'] < 7:
    aluno['situação'] = 'Recuperação'
else:
    aluno['situação'] = 'Reprovado'

print('-=' * 30)
for k, v in aluno.items():
    print('  - {} é igual a {}'.format(k, v))
