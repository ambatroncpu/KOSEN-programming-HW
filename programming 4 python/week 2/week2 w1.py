class dog :
    
    def __init__ (self,name,age) :
        self.name = name
        self.age = age

    def print_class(self) :
        print(f"the name is {self.name} which is {self.age} years old")


my_dog = dog("lucky",7)
print(f"my dog name is {my_dog.name}")
print(f"my dog is {my_dog.age} years old")
my_dog.print_class()

his_dog = dog("sigma",3257)
print(f"his dog name is {his_dog.name}")
print(f"his dog is {his_dog.age} years old")
his_dog.print_class()