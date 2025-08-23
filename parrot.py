from bird import Bird

# Clase Parrot que hereda de Bird
class Parrot(Bird):
    def __init__(self, name, age, species="Loro"):
        super().__init__(name, age, species)

    # Método para hablar
    def talk(self, phrase):
        print(f"{self.name} el loro dice: '{phrase}' ")