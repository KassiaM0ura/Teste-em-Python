lista=[]

while True:
 n=(int(input("Digite um valor:")))
 lista.append(n)

 letra=str(input("Quer continuar S ou N: ")).upper()
 if letra == "N":
    print("Fim!")
    break
 
print(f"Foram digitados {len(lista)} digitos na lista")

lista.sort(reverse=True)
print(f"Lista ordenda é {lista}")

if 5 in lista:
  print("Tem cinco(5) na lista ")
  
else:
  print("Não foi adicionado cinco(5) na lista") 


