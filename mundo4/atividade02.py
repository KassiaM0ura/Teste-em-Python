colocados=("Flamengo", 
           "Palmeiras",
           "Cruzeiro",
           "Fluminense",
           "Bhais",
           "Atjletico-PR",
           "Santos",
           "Bragantinho",
           "Vasco",
           "Atletico-MG",
           "São Paulo",
           "Corinthians",
           "Coritba",
           "Ec Vitória",
           "Mirassol",
           "Gremeio",
           "Botafogo",
           "internacional",
           "Remo",
           "chapecoense")
ordenada=tuple(sorted(colocados,key= str.upper))

print("Os 5 primeiros colocados são")
for cont in range (0,5):
 print("{} posição {}".format(cont + 1,colocados[cont]) )

print("==============================")

print("Os ultimos 4 colocados são:")
for cont in range(16,20):
 print("{} posição {}".format(cont + 1,colocados[cont]))


print("==============================")

print("Lista com os times em ordem alfabetica é {}".format('\n'.join(ordenada)))

print("==============================")
print("Chapecoense está na posição {} ".format(colocados.index("chapecoense")+ 1))