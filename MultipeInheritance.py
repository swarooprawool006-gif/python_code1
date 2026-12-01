class mother():

    def mother_name(self ,name ,age):
        print("Mother's name is:")
        print("Name:",name,"Age:",age)
class father():

    def father_name(self ,name ,age):
        print("Father's name is:")
        print("Name:",name,"Age:",age)    

class child(mother,father):
    def __init__(self,mother_name,father_name):
        print("Child's parents are:")
        print("Mother's name is :",mother_name,"Father's name is :",father_name)

Mother_name = input("Enter mother's name:")
Mother_age = int(input("Enter mother's age:"))
Father_name = input("Enter father's name:")
Father_age = int(input("Enter father's age:"))
c = child("Mother_name","Father_name")
print("Mother's name is:",Mother_name,"Mother's age is:",Mother_age)
print("Father's name is:",Father_name,"Father's age is:",Father_age)


    
    

