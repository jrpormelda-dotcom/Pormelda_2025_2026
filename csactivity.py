import json
from pathlib import Path

script_path = Path(__file__)
# print(f"Script path: {script_path}")
script_dir = script_path.parent
# print(f"Script directory: {script_dir}")
json_file = script_dir / 'studentsdatabase.json'

def load_file(filename = json_file) :
    with open(filename,'r') as file :
        return json.load(file)      

def save_file(data,filename = json_file) :
    with open(filename,'w') as file:
        json.dump(data, file , indent = 4)

def students_info():
    data = load_file()
    data = {"students":[]}
    save_file(data)

def create_studentsdetails(name, age, fcolor, fsub, fsong):
    data = load_file()
    students={}
    students["Name"] = name
    students["Age"] = age
    students["Favorite Color"] = fcolor
    students["Favorite Subject"] = fsub
    students ["Favorite Song"] =fsong
    data["students"].append(students)
    save_file(data)

def read_info():
    data = load_file()
    for i in data["students"]:
        print(i)
        print("----------------------")

def update_info(value):
    data = load_file()
    for i in range(len(data["students"])):
        data["students"][i]["PSHSCamp"] = value
    save_file(data)

def delete_color():
    data = load_file()
    forbidden_colors = ["Red", "Blue", "Yellow"]
    data["students"] = [
        s for s in data["students"] 
        if s["Favorite Color"] not in forbidden_colors
    ]
    
    save_file(data)



def main():
    students_info()
    create_studentsdetails("Jai", 13, "Yellow", "ValEd", "Too Good to Say Goodbye")
    create_studentsdetails("Mel", 14, "White", "Math1", "doubletake")
    create_studentsdetails("Chela", 14, "Crimson", "Bio", "All I need to here")
    create_studentsdetails("Leigh", 13, "Blue", "Bio", "8")
    create_studentsdetails("Andie", 14, "Purple","Chem", "Misteryoso")
    
    update_info("CVisC")
    delete_color()

    read_info()

main()