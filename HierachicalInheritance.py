class vehicle:
    def info(self):
        print("This is a vehicle")

class Car(vehicle):
    def car_info(self,name):
        print("Car name is :",name)

class truck(vehicle):
    def truck_info(self,name):
        print("Truck name is :",name)

obj1 = Car()
obj1.info()
obj1.car_info("BMW M4 CS")

obj2 = truck()
obj2.info()
obj2.truck_info("Ford Raptor")

