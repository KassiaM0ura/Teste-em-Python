lista=[]

while True:
 n=(int(input("Digite um valor:")))

 if n not in lista:
   lista.append(n)
   print("Volar adicionado!")

 else:
   print("Valor já foi adicionado, escolha outro! ")

 letra=str(input("Quer continuar escreva S para sim  e N para não[S/N]")).upper()
  
 if letra == "N":
  print("Fim de cadastro de numero!")

  lista.sort
  print(lista)


  break

