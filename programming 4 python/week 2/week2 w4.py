class car :

    def __init__(self,brand,name,year) :
        self.brand = brand
        self.name = name
        self.year = year
        self.__odometer = 0

    def update_odometer(self,km) :
        if km >= self.__odometer :
            self.__odometer = km
        else :
            print("You can't roll back an odometer")
    
    def increment_odometer(self,km) :
        if km < 0 :
            print("You can't roll back an odometer")
        else :
            self.__odometer += km

    def read_odometer(self) :
        print(f"odometer : {self.__odometer}")

my_new_car = car("Honda","Civic","2020")
my_new_car.update_odometer(2500)
my_new_car.read_odometer()
my_new_car.increment_odometer(10)
my_new_car.read_odometer()
my_new_car.update_odometer(50)
my_new_car.read_odometer()
my_new_car.increment_odometer(-100)
my_new_car.read_odometer()