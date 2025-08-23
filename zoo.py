# Clase Zoo para almacenar varios animales
class Zoo:
    def __init__(self):
        # Lista para guardar animales
        self.animals = []

    # Método para agregar un animal
    def add_animal(self, animal):
        self.animals.append(animal)

    # Método para mostrar todos los animales del zoológico
    def show_animals(self):
        print("Animales en el zoológico:")
        for animal in self.animals:
            print(f"- {animal.species} llamado {animal.name}, {animal.age} años")