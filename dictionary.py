student_dict = {
    "roll_number": 10,
    "name": "Saksham",# name is a key and saksham is value 
    "age": 20,
    "marks": 80,
    "marks":100,# marks is a key and 100 is value, but the previous value of marks will be overwritten by the new value of marks
    "course": "Ethical Hacking",
}

print(student_dict)

#accessing the value of a key in the dictionary using the key name
Roll_No = student_dict["roll_number"]
print("Roll Number of the student is:", Roll_No)

#some other way to get the value of a key in the dictionary is by using the get() method
roll_get = student_dict.get("roll_number")
print("Roll Number of the student is:", roll_get)

#adding a new key-value pair to the dictionary
student_dict["age"] = 15
print("Updated student dictionary:", student_dict)

#get all the keys in the dictionary
keys = student_dict.keys()
print("Keys in the student dictionary:", keys)

#getting all the values in the dictionary
All_Values = student_dict.values()
print("Values in the student dictionary:", All_Values) 

student_dict["course"] = "Python"
print("Updated student dictionary:", student_dict)

employee_dict = {
    "employee_id": 69,
    "name": "Puran Poli",
    "employee_dept": "software",
    "age": 20,
    "salary": 100000,
    "employee_exp": 2
}
print("Employee dictionary:", employee_dict)

name_get = employee_dict.get("name")
print("Name of the employee is:", name_get)

employee_dict["position"] = "Team Leader"
print("Updated employee dictionary:", employee_dict)

print("Department of the employee is:", employee_dict["employee_dept"])

#printing all the keys and values in the dictionary using a for loop
for key in employee_dict:
    print(key, ":", employee_dict[key])

#print all the keys one by one using a for loop
    for key in employee_dict.keys():
        print(key)

#print all the values one by one using a for loop
for value in employee_dict.values():
    print(value)

