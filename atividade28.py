from time import sleep

def contador(i,f,p):
    print(f"Contador de {i} ate {f} em {p} em {p}")
    sleep(2.5)

    if i < f:
        cont=i
        while cont <= f:
            print(f"{cont}", end=" ", flush=True)
            sleep(0.5)
            cont += p
        print("FIM!")
    else:
        cont = i
        while cont >= f:
            print(f"{cont}", end=' ', flush=True)
            sleep(0.5)
            cont-= p 
        print("FIM!")

    cont= i 
    while cont <= f:
        print (f'{cont}',end=' ')
        cont= cont + p
    print("FIM!")

contador(0,100,10)
