# reto_7.py

# ---------- IMPORTAR CLASES ----------
# Importamos las clases de cada tipo de mascota desde los otros archivos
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
            self.pets.append(animal)  # Intentamos agregar el objeto
            print(f"{animal.name} ahora pertenece a {self.name}.")  # Mensaje de confirmación
        except AttributeError:
            # Si el objeto no tiene el atributo 'name', mostramos error
            print(f"Error: el objeto '{animal}' no es una mascota válida.")

    def feed_all(self):
        """Alimenta a todas las mascotas del dueño"""
        if not self.pets:
            # Si el dueño no tiene mascotas, se informa
            print(f"{self.name} no tiene mascotas para alimentar.")
            return
        print(f"\n{self.name} está alimentando a todas sus mascotas:")
        for pet in self.pets:
            # Muestra el nombre, especie y edad de cada mascota
            print(f"- {pet.name} ({pet.species}, {pet.age} años) está siendo alimentado.")

# ---------- FUNCIONES AUXILIARES ----------
def create_pet():
    """Permite al usuario crear una mascota con nombre, edad y especie"""
    # Mostramos los tipos de mascotas disponibles
    print("\nTipos de mascotas disponibles:")
    print("1. Dog (Perro)")
    print("2. Cat (Gato)")
    print("3. Fish (Pez)")
    print("4. Parrot (Loro)")
    print("5. Eagle (Águila)")

    # Solicitamos al usuario que ingrese el tipo de mascota
    choice = input("Ingresa el número del tipo de mascota: ").strip()
    
    # Solicitamos los atributos de la mascota
    name = input("Ingresa el nombre de la mascota: ").strip()
    try:
        age = int(input("Ingresa la edad de la mascota (en años): ").strip())
    except ValueError:
        # Si el usuario ingresa algo inválido, asignamos edad 0
        print("Edad inválida, se asignará 0 años.")
        age = 0
    species = input("Ingresa la especie de la mascota: ").strip()

    # Creamos la instancia según el tipo seleccionado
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
        # Si el usuario ingresa un número inválido
        print("Opción inválida. Intenta de nuevo.")
        return None

if __name__ == "__main__":
    owners = []  # Lista para almacenar todos los dueños

    print("¡Bienvenido al sistema de gestión de mascotas!\n")

    # Bucle principal para agregar dueños
    while True:
        owner_name = input("Ingresa el nombre del dueño (o 'fin' para terminar): ").strip()
        if owner_name.lower() == "fin":
            # Salir si el usuario ingresa 'fin'
            break

        owner = Owner(owner_name)  # Creamos una instancia de Owner

        # Bucle para agregar mascotas a este dueño
        while True:
            add_pet = input(f"\n¿Deseas agregar una mascota para {owner.name}? (s/n): ").strip().lower()
            if add_pet != "s":
                # Si no desea agregar más mascotas, salimos del bucle
                break
            pet = create_pet()  # Llamamos a la función para crear una mascota
            if pet:
                owner.add_pet(pet)  # Agregamos la mascota al dueño

        # Agregamos el dueño con sus mascotas a la lista general
        owners.append(owner)

    # Alimentar a todas las mascotas de cada dueño
    for owner in owners:
        owner.feed_all()
