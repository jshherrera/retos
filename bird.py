from animal import Animal

class Bird(Animal):
    def fly(self):
        print(f"{self.name} está volando.")

    def migrate(self, destination):
        print(f"{self.name} está migrando hacia {destination}.")
