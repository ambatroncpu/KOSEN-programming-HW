from abc import ABC,abstractmethod

class bee(ABC) :
    @abstractmethod
    def fly(self) :
        pass
    def attack(self) :
        print("Attack against an instruder")

class honey_bee(bee) :
    def fly(self) :
        print("Looking for feed")

class hornet_bee(bee) :
    def fly(self) :
        print("Looking for enemy")

#bee = bee()

hb:bee = honey_bee()
hb.fly()
hb.attack()

hb:bee = hornet_bee()
hb.fly()
hb.attack()