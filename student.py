students = []

def display_students(name,old_name,new_name):
    students.append(name)
    if old_name in students:
        index = students.index(old_name)
        students[index] = new_name
        print("Student Management System")

display_students()