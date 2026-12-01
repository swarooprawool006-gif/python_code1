class animal:
    def species():
        pass

class dog(animal):
    def __init__(self,name,age,legs):
        self.name = name
        self.age = age
        self.legs = legs
    def species(self):
        return "Dog"
Name = input("Enter name of dog:")
Age = int(input("Enter age of dog:"))
Legs = int(input("Enter number of legs of dog:"))
d = dog(Name,Age,Legs)
print("Name of dog:", d.name)
print("Age of dog:", d.age)
print("Number of legs of dog:", d.legs)