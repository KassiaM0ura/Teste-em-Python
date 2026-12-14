lista=[]
lista_par=[]
lista_impar=[]

while True:
  n=(int(input("Digite um valor a lista:")))
  lista.append(n)

  resp = input("Quer continuar? [S/N] ").strip().upper()
  if resp == "N":
    break


for c, v in enumerate(lista):
  if v % 2 == 0:
    lista_par.append(v)
  else:
    lista_impar.append(v)

print(f"Lista completa: {lista}")
print(f"Números pares: {lista_par}")
print(f"Números ímpares: {lista_impar}")



