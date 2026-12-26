def leiaInt(msg):
    while True:
        try:
          n=int(input(msg))
        except(ValueError, TypeError):
            print("ERRO: por favor, digite um número inteiro valido.")
            continue
        else:
            return n
num = leiaInt("Digite um numero:")
print(num)