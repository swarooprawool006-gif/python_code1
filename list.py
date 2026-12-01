student_list = ["Jonny", "Bob", "Andy", "Saksham"]
print("original list:", student_list)  # Output: ['Jonny', 'Bob', 'Andy', 'Saksham']    
print(f"fourth student in the list is: {student_list[3]}")  # Output: fourth student in the list is: Saksham

employee_list = ["Momo","Ken","Omkar","Avi"]
print("original Employee List:", employee_list)  # Output: ['Momo', 'Ken', 'Omkar', 'Avi']

for employee in employee_list:
    print(employee) # Output: Momo, Ken, Omkar, Avi (each on a new line)

employee_list.append("Dalal")
print("Employee List after adding Dalal:", employee_list)  # Output: ['Momo', 'Ken', 'Omkar', 'Avi', 'Dalal']   

employee_list.remove("Ken")
print("Employee List after removing Ken:", employee_list)  # Output: ['Momo', 'Omkar', 'Avi', 'Dalal']

print("Remove Omkar from the list")
employee_list.remove("Omkar")
print("Employee List after removing Omkar:", employee_list)  # Output: ['Momo', 'Avi', 'Dalal']
