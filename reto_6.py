# reto_eagle.py
from bird import Bird

# ---------- Clase Eagle ----------
class Eagle(Bird):
    def __init__(self, name, age, species, altitude=0):
        super().__init__(name, age, species)
        self.altitude = altitude

    def fly_high(self, altitude):
        """El águila vuela a gran altitud"""
        self.altitude = altitude
        print(f"{self.name} está volando a {self.altitude} metros de altura.")

# ---------- MAIN ----------
if __name__ == "__main__":
    # Instancia del águila
    aguila_real = Eagle("Paco", 7, "Aquila chrysaetos")
    
    print(aguila_real.info())
    aguila_real.fly_high(1500)
    aguila_real.migrate("Montañas Rocosas")
    
if __name__ == "__main__":
    aguila_calva = Eagle("ivan",3,"Ágila calva")
    
    print(aguila_calva.info())
    aguila_calva.fly_high(2000)
    aguila_calva.migrate("Estado Unidos")
