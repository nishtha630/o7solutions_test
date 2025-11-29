print("Welcome to  Advanced Student grade  Management System!")
students=[{"name":"Alice","roll_no":101,"marks":[85,90,78],"average":84.33,"grade":"A"},{"name":"Bob","roll_no":102,"marks":[70,65,72],"average":69.0,"grade":"C"}]


print(students)

def add_student(students):
    name=input("Enter name :")
    roll_no=int(input("Enter roll_no"))
    
    marks=[]
    for i in range(3):
        value=int(input("Enter marks : "))
        marks.append(value)

    
    students.append(name)
    students.append(marks)
    students.append(roll_no)

    return students

def list_students(students):
     for i in students:
         print(students[i])
         

def search_student(students):
    name=input("Enter name: ")
    roll_no=int(input("Enter roll_no:"))

    for i in students:
        if name and roll_no in students:
            print(name,roll_no)
        
        else:
            print("No students found!")


def calculate_grade(students):
    for i in students:
        if students["average"]>=90 and students["average"]<100:
            print("A+")
        elif students["average"]>=80 and students["average"]<=89:
            print("A")
        elif students["average"]>=70 and students["average"]<=79:
            print("B")
        elif students["average"]>60 and students["average"]<=69:
            print("C")
        else:
            print("D")

option =input("Enter menu option :")

if option is "a":
    print(add_student(students))

elif option is "l":
    print(list_students(students))

elif option is "s":
    print(search_student(students))

elif option is "c":
    print(calculate_grade(students))

elif option is " q":
    print("goodbye!")

else:
    print("invalid")
    



    








    
    









    

       


    
