termo= int(input("digite seu termo:"))
razão= int(input("Digite a razão da PA:"))
cont= 1
total= 0
mais=10
while mais != 0:
    total = total + mais
    while cont <= total:
        print("{} ".format(termo), end="")
        termo= termo + razão
        cont += 1
    print("Pausa")
    mais= int(input("quantos termos você quer mostrar a mais? "))
print("fim")    
