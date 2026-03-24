student_data = {}
name = str(input("Enter your name: "))
age = int(input("Enter you age: "))
Favsub = str(input("Enter your favorite subject:"))

student_data["Name: "] = name
student_data["age: "] = age
student_data["Favorite Subject: "] = Favsub
print(student_data)

print (f"\nStudent Record:")
print("Name:", student_data["Name: "])
print("Age: ", student_data["age: "])
print("Favorite subject: ", student_data["Favorite Subject: "])
