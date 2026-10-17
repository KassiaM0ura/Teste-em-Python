# Superclasse (Classe-mãe)
class Animal:
    def __init__(self, nome=None):
        self.nome = nome

    def comer(self):
        print("Animal está comendo")


# Subclasse Dog herdando de Animal
class Dog(Animal):
    def latir(self):
        print("Au Au")


# Subclasse Cat herdando de Animal
class Cat(Animal):
    def miar(self):
        print("O mid saiu da line")


# Execução Principal (equivalente ao public static void main)
if __name__ == "__main__":
    a = Animal()
    a.comer()

    print("---")

    c = Cat()
    c.comer()  # Herdado de Animal
    c.miar()   # Exclusivo de Cat
    c.nome = "Garfield"
    print(f"Nome do gato: {c.nome}")

    print("---")

    d = Dog()
    d.comer()  # Herdado de Animal
    d.latir()  # Exclusivo de Dog
    d.nome = "Growlithe"
    print(f"Nome do cachorro: {d.nome}")