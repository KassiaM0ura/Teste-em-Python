from random import randint
v=0

while True:
  
 jogador=int(input("digite um valor:"))
 computador= randint(0,10)
 total = jogador + computador
 tipo = " "
 while tipo not in "PpIi": 
  tipo=str(input("PAR ou ÍMPAR?[ P/I ] ")).upper().strip()[0]

 print("Você jogou {} e o compuitador {}. E o total foi {} ".format( jogador,computador,total))

 if tipo == "P":
   if total % 2 == 0:
    print("Você Venceu!")
    v+=1
   else:
    print("Voce perdeu!")
    break
   
 elif tipo == "I":
    if total % 2 ==1:
     print("Você Venceu!")
     v+=1

    else: 
      print ("Você Perdeu!")
      break 
print("GAME OVER! Você venceu {} vezes.".format(v))