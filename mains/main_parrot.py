import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from parrot import Parrot

parrot1 = Parrot("rico",5,"loro")
parrot2 = Parrot("lorem",6,"loro")

parrot1.talk("Perro hp")
parrot2.talk("Quiere cacaco")