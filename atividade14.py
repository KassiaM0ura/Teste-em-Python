lista=[[], []]

for c in range(1,8):
 valor=(int(input(f"Digite um {c}ª valor a lista:")))

 if valor % 2 == 0:
   lista[0].append(valor)

 else:
    lista[1].append(valor)

lista[0].sort
lista[1].sort

print(f"Números pares: {lista[0]}")
print(f"Números ímpares: {lista[1]}")



