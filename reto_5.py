# reto_parrot.py
from bird import Bird

# ---------- Clase Parrot ----------
class Parrot(Bird):
    def __init__(self, name, age, species, color):
        super().__init__(name, age, species)
        self.color = color

    def talk(self, phrase):
        """El loro repite frases"""
        print(f"{self.name} dice: '{phrase}'")

if __name__ == "__main__":
    # Crear un loro
    parrot1 = Parrot("Pepe",5,"amazonas","rojo")
    parrot2 = Parrot("Rico",2,"amazonas","verde",)
    
    print(parrot1.info())
    parrot1.talk("Hola, soy un loro feliz!")
    parrot1.migrate("Brasil")

    parrot2.talk("Quiera caccao")
    parrot2.migrate("Colombia")
