listagem=("Pão",7.99,
       "Coxinha",4.99,
       "Pastel",4.99,
        "Suco",3.50,
        "Aguá", 0.99,
        "Enroladinho",4.99,
        "Pamonha", 3.99,
        "Biscoito",1.99
         
         )

print('-' * 40)
print(f'{"LISTAGEM DE PREÇOS":^40}')
print('-' * 40)

for n in range (0,len(listagem), 2):
     produto = listagem[n]
     preco = listagem[n + 1]
     print("{:.<30}  {:>5.2f}".format(produto,preco))
        #print(f'{produto:.<30} R$ {preco:>5.2f}')