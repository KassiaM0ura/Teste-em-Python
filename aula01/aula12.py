n1= 0
cont= 0 
soma= 0
n1=int(input("Digite um número [999 para parar]:")) 

while n1 != 999:
    soma= soma + n1
    cont= cont + 1
    n1=int(input("Digite um número [999 para parar]:")) 

print("Você digitou {} números".format(cont ))
print("A soma entre eles é {} ".format(soma))
print("fim")

    