from animal import Animal

# Clase Bird que hereda de Animal
class Bird(Animal):
    def __init__(self, name, age, species="Ave"):
        super().__init__(name, age, species)

    # Método para migrar
    def migrate(self):
        print(f"{self.name} el ave está migrando a otro lugar ")