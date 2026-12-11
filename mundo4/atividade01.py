
cont = (
    "zero",
    "um",
    "dois",
    "três",
    "quatro",
    "cinco",
    "seis",
    "sete",
    "oito",
    "nove",
    "dez",
    "onze",
    "doze",
    "treze",
    "quatorze",
    "quinze",
    "dezesseis",
    "dezessete",
    "dezoito",
    "dezenove",
    "vinte",
)

num=int(input("Digite um numero ente 0 e 20:"))
while num < 0  or num > 20:
   num=int(input("Tente novamento.Digite um numero ente 0 e 20:"))
print("Voce digitou o numero {} e em extensão é {}".format(num,cont[num] ))

