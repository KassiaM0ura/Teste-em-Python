
compra= 0 
quant=0
menor = 0
barato = ""
contador = 0

while True:

 nome=str(input("Digite o nome do produto:"))
 preço=float(input("Digite o preço do produto"))
 letra=str(input("Quer continuar [S/N]")).upper().strip()
 contador += 1
 compra += preço

 

 if preço > 1000:
  quant=quant+ 1

 if contador == 1 or preço < menor:
        menor = preço
        barato = nome

 if letra == "N":
  print("Fim de cadastro")
  break
print('''====================''')
print("O total da compra é {} ".format(compra))
print('''====================''')
print("{} produtos custam mais que R$1000.00 ".format(quant))
print('''====================''')
print("O produto mais barato foi {} que custa R${:.2f}".format(barato, menor))