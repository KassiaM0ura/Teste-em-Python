
import random

numeros=[]

for cont in range(4):
    valor=int(input("Digite um valor:"))
    numeros.append(valor)

numeros_tuplas= tuple(numeros)
print(numeros_tuplas)

print("O 9 apareceu {} vezes".format(numeros_tuplas.count(9))) # count quantas vezes 

if 3 in numeros_tuplas:
  print("O valor 3 foi digita pela primeira vez na posição: {}".format(numeros_tuplas.index(3)))
else:
   print("3 não foi digitado")

 #index mostra posição
print("O valores pares são:")
for n in numeros_tuplas:
 if n % 2 == 0:
    print("numeros pares são: {}".format(n))
    





  

