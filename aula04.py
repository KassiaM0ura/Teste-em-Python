valores=[]
#valores.append(5)
#valores.append(9)
#valores.append(4)

for cont in range(1,5):
    valores.append(int(input("Digite um valo:")))


for c, v in enumerate(valores):
    print(f"Na posição {c} encontrei o valor {v}!")
print("Cheguei ao final da lista") 