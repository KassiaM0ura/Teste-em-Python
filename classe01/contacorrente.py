class ContaCorrente:
    def __init__(self, numero, saldo_inicial):
        self.numero = numero
        self.saldo = saldo_inicial

    def debitar(self, valor):
        self.saldo -= valor

    def creditar(self, valor):
        self.saldo += valor