print('''====================''')
print("      Banco MS")
print('''====================''') 
valor=float(input("Digite o valor para saque R$:")) 

total=valor
ced= 50
tolced=0

while True:
    if total>=ced:
         total -= ced
         tolced+= 1
    else:
        print("Total de {} cédulas de R$ {}".format(tolced,ced))
        if ced == 50:
           ced = 20
        elif ced == 20:
             ced = 10
        elif ced == 10:
             ced = 1 
        tolced = 0
        if total == 0:
           break

