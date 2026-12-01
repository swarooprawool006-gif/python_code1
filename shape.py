
import math


class shape():
    def area():
        pass
    def peri():
        pass

class circle(shape):
    def __init__(self,r):
        self.r = r
    def area(self):
        return math.pi * self.r * self.r
    def peri(self):
        return 2 * math.pi * self.r
    
r= int(input("Enter radius of circle:"))
c= circle(r)
c_area = round(c.area(),2)
c_peri = round(c.peri(),2)
print("Area of circle:", c_area)
print("Perimeter of circle:", c_peri)
