import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dog import Dog

dog1= Dog("lukkas",5,"perro")

dog1.fetch("palo")
dog2 = Dog("sancho",10,"perro")
dog2.fetch("camiseta")
dog2.compare_age(dog1)