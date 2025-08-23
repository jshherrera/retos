from animal import Animal

class Dog(Animal):
    def fetch(self, obj):
        print(f"{self.name} trajo un {obj}.")

    def fetch(self, obj):
        """Hace que el perro traiga un objeto"""
        print(f"{self.name} corrió y trajo un {obj}.")

    def compare_age(self, other_dog):
        """Compara la edad de este perro con otro perro"""
        if self.age > other_dog.age:
            print(f"{self.name} ({self.age} años) es mayor que {other_dog.name} ({other_dog.age} años).")
        elif self.age < other_dog.age:
            print(f"{other_dog.name} ({other_dog.age} años) es mayor que {self.name} ({self.age} años).")
        else:
            print(f"{self.name} y {other_dog.name} tienen la misma edad ({self.age} años).")

# --- MAIN ---
if __name__ == "__main__":
    dog1 = Dog("Rex", 5,"pastor aleman")
    dog2 = Dog("Max", 3,"labrador")
    dog3 = Dog("kyra",5,"cocker")
    dog4 = Dog("lukkas",5,"pitbull")

    dog1.fetch("pelota")
    dog1.compare_age(dog2)

    dog3.fetch("palo")
    dog3.compare_age(dog4)
