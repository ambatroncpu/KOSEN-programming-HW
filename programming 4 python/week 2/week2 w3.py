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
    
    def read_odometer(self) :
        print(f"odometer : {self.__odometer}")

    def show_info(self) :
        print(f"brand : {self.brand}\nname : {self.name}\nyear : {self.year}")

my_new_car = car("Honda","Civic","2020")
my_new_car.show_info()

my_new_car.brand = "TOYOTA"
my_new_car.name = "YARIS ATV"
my_new_car.year = "2025"
my_new_car.show_info()

my_new_car.update_odometer(2500)
my_new_car.read_odometer()
my_new_car.update_odometer(50)
my_new_car.read_odometer()