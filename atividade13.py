pessoa=[]
dado=[]

while True:

 dado.append(str(input("Nome:")))
 dado.append(float(input("Peso:")))
 pessoa.append(dado[:])
 dado.clear()


 letra=str(input("Quer continuar S ou N: ")).upper()
 if letra == "N":
   print("Fim!")
   break

print(f"Foram cadastradas {len(pessoa)}")

pesos = [v[1] for v in pessoa]

maior=max(pesos )
menor=min(pesos)

print(f"As pessoa mais pesada foi:")
for v in pessoa:
  if v[1] == maior:
    print(v)

print(f"As pessoa mais leves foram:")
for v in pessoa:
 if v[1] == menor:
    print(v)
    