from bird import Bird

# Clase Eagle que hereda de Bird
class Eagle(Bird):
    def __init__(self, name, age, altitude, species="Águila"):
        super().__init__(name, age, species)
        # Altitud de vuelo del águila
        self.altitude = altitude

    # Método para mostrar altitud de vuelo
    def show_altitude(self):
        print(f"{self.name} el águila vuela a {self.altitude} metros 🦅")