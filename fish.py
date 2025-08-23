from animal import Animal

# Clase Fish que hereda de Animal
class Fish(Animal):
    def __init__(self, name, age, species="Pez"):
        super().__init__(name, age, species)

    # Método para nadar
    def swim(self):
        print(f"{self.name} el pez está nadando en el mar 🐟")