from animal import Animal

# Clase Dog que hereda de Animal
class Dog(Animal):
    def __init__(self, name, age, species="Perro"):
        # Llamamos al constructor de Animal
        super().__init__(name, age, species)

    # Método para que el perro traiga un objeto
    def fetch(self, item):
        print(f"{self.name} trajo el/la {item}")

    # Método para comparar la edad de dos perros
    def compare_age(self, other_dog):
        if self.age > other_dog.age:
            print(f"{self.name} es mayor que {other_dog.name}")
        elif self.age < other_dog.age:
            print(f"{other_dog.name} es mayor que {self.name}")
        else:
            print(f"{self.name} y {other_dog.name} tienen la misma edad")