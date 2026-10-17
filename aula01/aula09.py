v1 = int(input("Digite o valor:"))
v2 = int(input("Digite o valor:"))
opção = 0
while opção != 5:
    print('''
    [1]somar
    [2]multiplicar
    [3]maior
    [4]novos números
    [5]sair do programa 
    ''')
    opção= int(input("Qual é sua opção?"))

    if opção == 1:
        soma= v1 + v2 
        print(" O valor da soma entre {} e {} é {}". format(v1,v2,soma))
     
    elif opção == 2:
        multi= v1 * v2
        print("O valor da multiplicação entre {} e {} é {}".format(v1,v2,multi))

    elif opção == 3:
        if v1 > v2:
            print("V1 é maior que V2")
        else:
            print("V2 é maior que V1")

    elif opção == 4:
        v1= int(input("Digite um valor:"))
        v2= int(input("Digite um segundo valor:"))
    else:
        print("finalizado")
print("Programa Finalizado")