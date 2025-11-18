class fish :
    def __init__(self,weight,color) :
        self.weight = weight
        self.color = color
    
    def info(self) :
        print(f"{self.weight},{self.color}")

class seahorse(fish) :
    def __init__(self,weight,color) :
        super().__init__(weight,color)

test = seahorse(50,"black")
test.info()