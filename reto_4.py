from animal import Animal

class Cat(Animal):

        # Método que simula que el gato está durmiendo
    def sleep(self):
        print(f"{self.name} es un gato ({self.species}) que está durmiendo en la sala")
    def sleep2(self):
        print(f"{self.name}es un gato({self.species})que está durmiendo en la cama")


# MAIN
if __name__ == "__main__":
    # Crear un gato
    cat1 = Cat("Michi", 2,"siamaes")
    cat2 = Cat("lunna",9,"criollo")

    # Llamar al método sleep
    cat1.sleep()
    cat2.sleep2()
