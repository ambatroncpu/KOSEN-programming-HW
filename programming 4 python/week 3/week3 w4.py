class PET :
    def __init__(self,age,weight,gender) :
        self.age = age
        self.weight = weight
        self.gender = gender

class Dog(PET) :
    def __init__(self,age,weight,gender,fang) :
        super().__init__(age,weight,gender)
        self.fang = fang
    
    def p(self) :
        print(f"DOG\nage : {self.age}\nWeight : {self.weight}\ngender : {self.gender}\nfang size : {self.fang}\n")

class Cat(PET) :
    def __init__(self,age,weight,gender,fang) :
        super().__init__(age,weight,gender)
        self.fang = fang

    def p(self) :
        print(f"CAT\nage : {self.age}\nWeight : {self.weight}\ngender : {self.gender}\nfang size : {self.fang}\n")

class Bird(PET) :
    def __init__(self,age,weight,gender,wing) :
        super().__init__(age,weight,gender)
        self.wing = wing

    def p(self) :
        print(f"BIRD\nage : {self.age}\nWeight : {self.weight}\ngender : {self.gender}\nfang size : {self.wing}\n")

dog = Dog(68,2,"sigma",30)
cat = Cat(0.2,38,"male",-3)
bird = Bird(89,58,"biggest bird",90000)

dog.p()
cat.p()
bird.p()