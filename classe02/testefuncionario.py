from classe02.funcionario import Funcionario
from classe02.gerente import Gerente
from classe02.diretor import Diretor
from classe02.secretario import Secretario
from classe02.presidente import Presidente


funcionario = Funcionario("João", 2000)
gerente = Gerente("Maria", 4000)
diretor = Diretor("Carlos", 6000)
secretario = Secretario("Ana", 2500)
presidente = Presidente("Pedro", 10000)


print("Funcionário:", funcionario.nome, "- Bônus:", funcionario.calcular_bonus())
print("Gerente:", gerente.nome, "- Bônus:", gerente.calcular_bonus())
print("Diretor:", diretor.nome, "- Bônus:", diretor.calcular_bonus())
print("Secretário:", secretario.nome, "- Bônus:", secretario.calcular_bonus())
print("Presidente:", presidente.nome, "- Bônus:", presidente.calcular_bonus())