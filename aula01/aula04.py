print("------Emprstimo no Banco------")
valor=float(input("Digite o valor da casa:"))
salario=float(input("Digite seu salario:"))
parcela=int(input("Digite em qunats parcelas vai ser:"))
prestacao=  valor/(parcela*12)
emprestimo= salario * 30/100
print("Para pagar uma casa de R${:.2f} em {} anos ".format(valor,parcela),end="")
print(" a prestação sera de R${:.2f}".format(prestacao))
if prestacao<= emprestimo:
 print("Emprestimo Concedido")

else:
 print("Emprestimo negado")