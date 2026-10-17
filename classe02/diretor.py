from .funcionario import Funcionario

class Diretor(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.15