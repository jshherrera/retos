# reto_9_interactivo.py

# ---------- IMPORTAR CLASES ----------
from reto_2_y_8 import Dog
from reto_4 import Cat
from reto_1 import Fish
from reto_5 import Parrot
from reto_6 import Eagle

# ---------- CLASE OWNER ----------
class Owner:
    """Clase que representa un dueño de mascotas"""
    
    def __init__(self, name):
        """Inicializa el dueño con su nombre y lista de mascotas"""
        self.name = name
        self.pets = []  # Lista de mascotas del dueño

    def add_pet(self, animal):
        """Agrega un animal a la lista de mascotas"""
        if animal is None:
            print("No se agregó ninguna mascota porque el valor ingresado no es válido.")
            return
        try:
            self.pets.append(animal)
            print(f"{animal.name} ahora pertenece a {self.name}.")
        except AttributeError:
            print(f"Error: el objeto '{animal}' no es una mascota válida.")

# ---------- CLASE VETERINARIAN ----------
class Veterinarian:
    """Clase que representa un veterinario"""

    def __init__(self, name):
        """Inicializa el veterinario con su nombre"""
        self.name = name

    def checkup(self, animal):
        """Realiza un chequeo a una mascota y muestra un mensaje"""
        try:
            print(f"{self.name} está revisando a {animal.name} ({animal.species}, {animal.age} años).")
        except AttributeError:
            print("Error: el objeto recibido no es una mascota válida.")

# ---------- FUNCIONES AUXILIARES ----------
def create_pet():
    """Permite al usuario crear una mascota con nombre, edad y especie
    Si se ingresa un valor inválido retorna None"""
    print("\nTipos de mascotas disponibles:")
    print("1. Dog (Perro)")
    print("2. Cat (Gato)")
    print("3. Fish (Pez)")
    print("4. Parrot (Loro)")
    print("5. Eagle (Águila)")

    choice = input("Ingresa el número del tipo de mascota: ").strip()
    
    # Validación del valor ingresado
    if choice not in ["1","2","3","4","5"]:
        print("Valor inválido. No se creó ninguna mascota.")
        return None

    name = input("Ingresa el nombre de la mascota: ").strip()
    
    # Validar edad
    while True:
        try:
            age = int(input("Ingresa la edad de la mascota (en años): ").strip())
            break
        except ValueError:
            print("Edad inválida. Ingresa un número entero.")

    species = input("Ingresa la especie de la mascota: ").strip()

    # Crear la instancia correspondiente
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

# ---------- MAIN ----------
if __name__ == "__main__":
    owners = []  # Lista de dueños
    print("¡Bienvenido al sistema interactivo de revisión veterinaria!\n")

    # Crear un veterinario
    vet_name = input("Ingresa el nombre del veterinario: ").strip()
    vet = Veterinarian(vet_name)

    # Bucle principal para agregar dueños y sus mascotas
    while True:
        owner_name = input("\nIngresa el nombre del dueño (o 'fin' para terminar): ").strip()
        if owner_name.lower() == "fin":
            break

        owner = Owner(owner_name)

        # Bucle para agregar mascotas al dueño
        while True:
            add_pet = input(f"\n¿Deseas agregar una mascota para {owner.name}? (s/n): ").strip().lower()
            if add_pet != "s":
                break
            pet = create_pet()  # Crear mascota
            owner.add_pet(pet)  # Agregar solo si es válida (None es manejado dentro de add_pet)

        owners.append(owner)  # Guardar dueño con sus mascotas

    # Revisión veterinaria interactiva
    print("\n=== Revisión veterinaria de todas las mascotas ===")
    for owner in owners:
        if not owner.pets:
            continue
        print(f"\nDueño: {owner.name}")
        for pet in owner.pets:
            vet.checkup(pet)  # Veterinario revisa cada mascota
