from classe01.contacorrente import ContaCorrente

conta = ContaCorrente(123, 500.00)

print(f"Saldo inicial: R$ {conta.saldo:.2f}")

conta.debitar(100.00)
print(f"Após débito: R$ {conta.saldo:.2f}")

conta.creditar(200.00)
print(f"Após crédito: R$ {conta.saldo:.2f}")