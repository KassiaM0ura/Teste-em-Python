cont=0
soma=0
n=0

 
while True:
 n=int(input("Digite um numero inteiro:"))
 if n == 999:
  break
 cont=cont+1
 soma= soma+n

print("Foram {} numeros e o resultado da soma entre eles é {} ".format(cont,soma))
