# create class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# herance
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # construct
        self.storage = storage
        self.__battery = battery  

    def charge(self, amount):
        """Carregar bateria"""
        self.__battery = min(100, self.__battery + amount)
        print(f"Bateria carregada para {self.__battery}%")

    def get_battery(self):
        """Verificar nível da bateria"""
        return self.__battery

    def use(self, hours):
        """Simula uso drenando bateria"""
        drain = hours * 10
        self.__battery = max(0, self.__battery - drain)
        print(f"Usado por {hours}h, bateria agora {self.__battery}%")


#polimorfism

class Car:
    def move(self):
        print("Dirigindo na estrada...")

class Plane:
    def move(self):
        print("Voando pelo céu...")

class Boat:
    def move(self):
        print("Navegando no mar...")


if __name__ == "__main__":

    print("=== Testando Classe Smartphone ===")
    phone = Smartphone("Samsung", "Galaxy A50", "128GB", 80)
    print(phone.info())          # Samsung Galaxy A50
    phone.use(3)                 # drena bateria
    phone.charge(25)             # recarrega
    print(f"Bateria atual: {phone.get_battery()}%")

    print("\n=== Testando Polimorfismo ===")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()
#end
