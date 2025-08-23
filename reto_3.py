# reto_3_validado_comentado.py
# Zoológico interactivo donde el usuario ingresa animales
# Incluye validaciones para que solo se agreguen valores correctos

# ---------- Clases base ----------
class Animal:
    """Clase base para todos los animales"""
    def __init__(self, name, age, species):
        self.name = name          # Nombre del animal
        self.age = age            # Edad en años
        self.species = species    # Especie del animal

    def info(self):
        """Devuelve información del animal como cadena de texto"""
        return f"{self.species} llamado {self.name}, {self.age} años"

# ---------- Mamíferos ----------
class Dog(Animal):
    """Clase Dog que hereda de Animal"""
    pass 

class Cat(Animal):
    """Clase Cat que hereda de Animal"""
    pass 

# ---------- Aves ----------
class Bird(Animal):
    """Clase base para aves"""
    pass  

class Parrot(Bird):
    """Clase Loro"""
    def __init__(self, name, age, species, color):
        super().__init__(name, age, species)  # Hereda atributos de Bird/Animal
        self.color = color                     # Color del loro

class Eagle(Bird):
    """Clase Águila"""
    def __init__(self, name, age, species, altitude=0):
        super().__init__(name, age, species)  # Hereda atributos de Bird/Animal
        self.altitude = altitude              

# ---------- Peces ----------
class Fish(Animal):
    """Clase Fish que hereda de Animal"""
    pass 

# ---------- Clase Zoo ----------
class Zoo:
    """Clase para almacenar y mostrar animales"""
    def __init__(self):
        self.animals = []  # Lista vacía donde se guardarán las instancias de animales

    def add_animal(self, animal):
        """Agrega un animal al zoológico"""
        self.animals.append(animal)                     # Añade la instancia a la lista
        print(f"{animal.name} ha sido agregado al zoológico.")  # Mensaje de confirmación

    def show_animals(self):
        """Muestra todos los animales del zoológico"""
        print("\nAnimales en el zoológico:")
        for animal in self.animals:                     # Recorre cada animal en la lista
            print(f"- {animal.info()}")                 # Muestra la información usando info()

# ---------- Función de validación ----------
def pedir_entero(prompt):
    """
    Función para pedir un número entero al usuario.
    Repite la solicitud hasta que se ingrese un valor válido.
    """
    while True:
        try:
            valor = int(input(prompt))  # Intentar convertir la entrada a entero
            return valor                # Si es correcto, retornar el valor
        except ValueError:
            print("¡Error! Debes ingresar un número entero válido.")  # Mensaje de error

# ---------- MAIN ----------
if __name__ == "__main__":
    print("¡Bienvenido al Zoológico Interactivo!")  # Mensaje de bienvenida
    zoo = Zoo()  # Crear una instancia de Zoo para almacenar los animales

    # Preguntar al usuario cuántos animales desea agregar
    cantidad = pedir_entero("¿Cuántos animales quieres agregar al zoológico? ")

    # Bucle para ingresar los datos de cada animal
    for i in range(cantidad):
        print(f"\n--- Animal {i+1} ---")  # Separador visual para cada animal

        # Pedir tipo de animal y validar que sea válido
        tipo = input("Tipo de animal (perro/gato/loro/aguila/pez): ").strip().lower()
        if tipo not in ["perro", "gato", "loro", "aguila", "pez"]:
            print("Tipo de animal no válido, se omite este animal.")  # Mensaje de error
            continue  # Saltar al siguiente animal si el tipo es incorrecto

        # Pedir nombre y validar que no esté vacío
        nombre = input("Nombre: ").strip()
        if not nombre:
            print("Nombre inválido, se omite este animal.")
            continue

        # Pedir edad y validar usando la función pedir_entero
        edad = pedir_entero("Edad: ")

        # Pedir especie y validar que no esté vacía
        especie = input("Especie: ").strip()
        if not especie:
            print("Especie inválida, se omite este animal.")
            continue

        # Crear instancias según el tipo
        if tipo == "perro":
            animal = Dog(nombre, edad, especie)
        elif tipo == "gato":
            animal = Cat(nombre, edad, especie)
        elif tipo == "loro":
            color = input("Color del loro: ").strip()  # Pedir color del loro
            if not color:
                print("Color inválido, se omite este animal.")
                continue
            animal = Parrot(nombre, edad, especie, color)
        elif tipo == "aguila":
            altitud = pedir_entero("Altitud del águila (m): ")  # Pedir altitud y validar
            animal = Eagle(nombre, edad, especie, altitud)
        elif tipo == "pez":
            animal = Fish(nombre, edad, especie)

        # Agregar el animal al zoo
        zoo.add_animal(animal)

    # Mostrar todos los animales válidos agregados
    zoo.show_animals()
