# Clase Veterinarian
class Veterinarian:
    def __init__(self, name):
        self.name = name

    # Método para hacer chequeo a un animal
    def checkup(self, animal):
        print(f"El veterinario {self.name} está revisando a {animal.name} ({animal.species}) ")