class Car:
    def __init__(self,maker,model,year) :
        self.maker = maker
        self.model = model
        self.year = year
        self.__odometer = 0

class Battery:
    def __init__(self) :
        self.left = 37
    def read_battery_meter(self) :
        print(f"{self.left}%")

class ElectricCar(Car) :
    def __init__(self,maker,model,year) :
        super().__init__(maker,model,year)
        self.battery = Battery()

my_E_car = ElectricCar("tesla","model S","2022")
my_E_car.battery.read_battery_meter()