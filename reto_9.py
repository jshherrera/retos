
from reto_2_y_8 import Dog
from reto_4 import Cat
from reto_1 import Fish
from reto_5 import Parrot
from reto_6 import Eagle

# ---------- CLASE OWNER ----------
class Owner:
    """Clase que representa un dueño de mascotas"""
    
    def __init__(self, name):
        """Constructor que inicializa el nombre del dueño y su lista de mascotas"""
        self.name = name
        self.pets = []  # Lista para almacenar las mascotas del dueño

    def add_pet(self, animal):
        """Agrega un animal a la lista de mascotas del dueño"""
        try:
            self.pets.append(animal)  # Intentamos agregar la mascota
            print(f"{animal.name} ahora pertenece a {self.name}.")  # Confirmación
        except AttributeError:
            print(f"Error: el objeto '{animal}' no es una mascota válida.")

    def feed_all(self):
        """Alimenta a todas las mascotas del dueño"""
        if not self.pets:
            print(f"{self.name} no tiene mascotas para alimentar.")
            return
        print(f"\n{self.name} está alimentando a todas sus mascotas:")
        for pet in self.pets:
            print(f"- {pet.name} ({pet.species}, {pet.age} años) está siendo alimentado.")

# ---------- CLASE VETERINARIAN ----------
class Veterinarian:
    """Clase que representa un veterinario"""

    def __init__(self, name):
        """Constructor que inicializa el nombre del veterinario"""
        self.name = name

    def checkup(self, animal):
        """Realiza un chequeo a una mascota y muestra un mensaje"""
        try:
            print(f"{self.name} está revisando a {animal.name} ({animal.species}, {animal.age} años).")
        except AttributeError:
            print("Error: el objeto recibido no es una mascota válida.")

# ---------- FUNCIONES AUXILIARES ----------
def create_pet():
    """Permite al usuario crear una mascota con nombre, edad y especie"""
    print("\nTipos de mascotas disponibles:")
    print("1. Dog (Perro)")
    print("2. Cat (Gato)")
    print("3. Fish (Pez)")
    print("4. Parrot (Loro)")
    print("5. Eagle (Águila)")

    choice = input("Ingresa el número del tipo de mascota: ").strip()
    name = input("Ingresa el nombre de la mascota: ").strip()
    try:
        age = int(input("Ingresa la edad de la mascota (en años): ").strip())
    except ValueError:
        print("Edad inválida, se asignará 0 años.")
        age = 0
    species = input("Ingresa la especie de la mascota: ").strip()

    # Crear la instancia según la elección
    if choice == "1":
        return Dog(name, age, species)
    elif choice == "2":
        return Cat(name, age, species)
    elif choice == "3":
        return Fish(name, age, species)
    elif choice == "4":
        return Parrot(name, age, species)
    elif choice == "5":
        return Eagle(name, age, species)
    else:
        print("Opción inválida. Intenta de nuevo.")
        return None

# ---------- MAIN ----------
if __name__ == "__main__":
    owners = []  # Lista de dueños
    print("¡Bienvenido al sistema interactivo de gestión de mascotas!\n")

    # Crear un veterinario
    vet_name = input("Ingresa el nombre del veterinario: ").strip()
    vet = Veterinarian(vet_name)

    # Bucle principal para agregar dueños
    while True:
        owner_name = input("\nIngresa el nombre del dueño (o 'fin' para terminar): ").strip()
        if owner_name.lower() == "fin":
            break

        owner = Owner(owner_name)  # Crear dueño

        # Bucle para agregar mascotas al dueño
        while True:
            add_pet = input(f"\n¿Deseas agregar una mascota para {owner.name}? (s/n): ").strip().lower()
            if add_pet != "s":
                break
            pet = create_pet()  # Crear mascota
            if pet:
                owner.add_pet(pet)

        owners.append(owner)  # Agregar dueño a la lista general

    # Bucle para revisión veterinaria
    for owner in owners:
        if not owner.pets:
            continue  # Saltar dueños sin mascotas
        print(f"\n--- Revisión veterinaria de {owner.name} ---")
        for pet in owner.pets:
            vet.checkup(pet)  # Veterinario revisa cada mascota

    # Alimentar a todas las mascotas
    for owner in owners:
        owner.feed_all()

