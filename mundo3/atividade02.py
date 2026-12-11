cont=0
cont1=0
cont3=0

print('''====================
 Cadastro de Pessoas
====================''')
while True:
 print('''====================''')
 idade=int(input("digite sua idade:"))
 print('''====================''')
 sexo=str(input("Digite seu sexo F para femenino e M para masculino [F/M]:")).upper()
 print('''====================''')
 letra=str(input("Quer continuar escreva S para sim  e N para não[S/N]")).upper()
 print('''====================''')
 if idade>18:
  cont=cont+1

 if sexo == "M":
  cont1= cont1+1
  
 if sexo == "F" and idade < 20:
  cont3=cont3+1
 
 if letra == "N":
   print("Fim do registro, volte sempre!")

   break
 
print("{} são maiores de idade".format(cont))
print("{} Homen foi cadastrado".format(cont1))
print("{} Mulheres cadastrada tem menos que 20 anos".format(cont3))