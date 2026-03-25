# import module
# from module import something
# from module import *
from Student import Student
import json
import yaml
import os

students = []

def listStudent(student_data: list[Student]):
    print("Index\tName\tRoll Number\tYear")
    for i, student in enumerate(student_data):
        print(f"{i}\t{student.name}\t{student.roll_number}\t{student.year}")

def saveAll(student_data: list[Student]):
    listStudent(student_data)
    choice = int(input("Choose Output format JSON=1 YAML=2 (Default YAML): ") or 2)
    if choice == 1: ext = "json"
    else: ext = "yaml"
    for student in student_data:
        student.save(f"{student.name}-{student.year}-{student.roll_number}.{ext}")

def importStudentSave(*args):
    global students
    file_list = [x for x in os.listdir() if (("json" in x.split('.')[-1]) or ("yaml" in x.split('.')[-1]))]
    for x in file_list:
        with open(x, 'rt') as f:
            ext = x.split('.')[-1]
            should_import = input(f"Import {x}? ")
            if should_import.lower() != 'y':
                continue
            if ext == 'json':
                student = Student(**json.load(f))
                students.append(student)
            elif ext == 'yaml':
                student = Student(**yaml.safe_load(f))
                students.append(student)
            else:
                raise Exception("File Not Supported")
            print(f"{x} has been Imported.")

menu_options = {
    "l": ("List students", listStudent),
    "sa": ("Save All Student Data", saveAll),
    "la": ("Load All Data", importStudentSave),
    "q": ("Quit the Program", exit)
}

while True:
    if "y" in input("Do you want to add a Student? (y/n)").lower():
        student_data = {
            "name": input("Enter Student name: "),
            "year": int(input("Enter Student Year: ")),
            "roll_number": int(input("Enter Student's roll number: "))
        }
        len_subjects = int(input("How many Subjects does the Student Have?: "))
        subjects = {}
        for x in range(len_subjects):
            sname = input("Subject Name: ").lower()
            subjects[sname] = float(input("Marks: "))

        students.append(Student(*student_data.values(), **subjects))
    else:
        print("Help menu\nKey = Action")
        for key, data in menu_options.items():
            print(f"{key}= {data}")
        usr_input = input("Enter a Choice: ")
        menu_options.get(usr_input.lower())[1](students)
