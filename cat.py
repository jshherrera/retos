from animal import Animal

# Clase Cat que hereda de Animal
class Cat(Animal):
    def __init__(self, name, age, species="Gato"):
        super().__init__(name, age, species)

    # Método para que el gato duerma
    def sleep(self):
        print(f"{self.name} el gato está tomando una siesta ")