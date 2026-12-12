valores=[]
for cont in range(1,5):
  valores.append(int(input("Digite uma valor para a posição {}:".format(len(valores)+1))))

menor=min(valores)
maior=max(valores)

print("O maior valor digitado foi {}".format(maior),end="")
for p, v in enumerate(valores, start=1):
  if v== maior:
    print(", na {}ª posição".format(p))

print("O menor valor digitado foi {} ".format(menor),end="")
for p, v in  enumerate(valores, start=1):
  if v == menor:
    print(",na {}ª posição".format(p))


  