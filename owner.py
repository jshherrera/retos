# Clase Owner para manejar animales
class Owner:
    def __init__(self, name):
        self.name = name
        self.animals = []  # Lista de animales que posee

    # Método para agregar un animal al dueño
    def add_animal(self, animal):
        self.animals.append(animal)

    # Método para alimentar a todos los animales
    def feed_animals(self):
        for animal in self.animals:
            print(f"{self.name} está alimentando a {animal.name} ({animal.species}) ")