from animal import Animal

class Fish(Animal):
    def __init__(self, name, age, species="Pez"):
        super().__init__(name, age, species)



# Método que imprime un mensaje indicando que el pez está nadando
    def swim1(self):
        print(f"{self.name} está nadando sin rumbo en el mar")
    def swim2(self):
        print(f"{self.name} está nadando buscando a nemo")
    def swim3(self):
        print(f"{self.name} esta nadando junto a Marlin")




# --- MAIN ---
if __name__ == "__main__":
    fish1 = Fish("Nemo", 1, "pez payaso")
    fish1.swim1()

    fish2 = Fish("Marlin",4,"pez ´payaso")
    fish2.swim2()

    fish3 = Fish("Dory",4,"cirujano azul")
    fish3.swim3()


