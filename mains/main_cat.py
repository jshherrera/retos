import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cat import Cat

cat1 = Cat("luna",3,"gato")
cat2 = Cat("felina",7,"gato")

cat1.sleep()
cat2.sleep()