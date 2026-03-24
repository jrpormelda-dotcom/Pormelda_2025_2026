students = []
for i in range(3):
    name = input("Enter name: ")
    age = input("enter age: ")
    grade = input("enter grade: ")
    
    student_dict = { 
        "name": name,
        "age" : age,
        "grade" : grade
    } 
    students.append(student_dict)

print("\nClass Directory:")  
for student in students:
    print(f"{student['name']:<5}|Age: {student['age']}| Grade: {student['grade']}")
