class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

class StudentMgmtSystem:
    def __init__(self):
        self.students_list = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.students_list.append(student)
        return True

    def display_students(self):
        if not self.students_list:
            print("No students found.")
            return
        for student in self.students_list:
            student.display()


def main():
    system = StudentMgmtSystem()
    system.add_student("Saksham", 1, 34)
    system.display_students()

if __name__ == "__main__":
    main()       
        