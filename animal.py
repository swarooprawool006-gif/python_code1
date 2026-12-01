class animal:
    def species():
        pass

class dog(animal):
    def __init__(self,name):
        self.name = name
    def species(self):
        return "Dog"
Name = input("Enter name of dog:")
d = dog(Name)
print("Name of dog:", d.name)    