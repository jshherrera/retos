import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dog import Dog
from cat import Cat
from bird import Bird
from parrot import Parrot
from eagle import Eagle
from fish import Fish
from zoo import Zoo
from owner import Owner
from veterinarian import Veterinarian

# Crear animales
dog1 = Dog("Firulais", 5)
dog2 = Dog("Bobby", 7)
cat1 = Cat("Michi", 3)
parrot1 = Parrot("Pepe", 2)
eagle1 = Eagle("Águila Real", 4, 1200)
fish1 = Fish("Nemo", 1)

# Probar métodos
dog1.fetch("pelota")
dog2.compare_age(dog1)
cat1.sleep()
parrot1.talk("Hola amigos")
eagle1.show_altitude()
fish1.swim()

# Crear zoológico y agregar animales
zoo = Zoo()
zoo.add_animal(dog1)
zoo.add_animal(cat1)
zoo.add_animal(parrot1)
zoo.add_animal(eagle1)
zoo.add_animal(fish1)
zoo.show_animals()

# Crear dueño y alimentar animales
owner = Owner("Carlos")
owner.add_animal(dog1)
owner.add_animal(cat1)
owner.feed_animals()



# Veterinario revisa un animal
vet = Veterinarian("Dr. López")
vet.checkup(dog1)