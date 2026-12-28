
students = {}
while True:
    print("Menu")
    print(f"""1. add student
2. view all students
3. search student by name
4. delete student by name
5. exit""")
    
    choice = input("Enter your choice between 1 to 5: ")
    if choice == "1":
        name = input("Enter the student name: ")
        age = input("Enter the student age: ")
        grade = input("Enter the student grade: ")
        students[name] = {"age":[age] , "grade":[grade]}
        print("added successfully!")

    elif choice == "2":
        print  (f"students data")
        for name , data in students.items():
            print(f"====={name}====")
            print(f" age: {age}")
            print(f" grade: {grade}")
    
    elif choice == "3" :
        print  (f" search students data")
        search_name = input("enter the name: ")
        for name in students.keys():
            if search_name == name:
                print(f"{name} is available")
            else:
                print("Not found!")

    elif choice == "4":
        print  (f"delete students data")
        name = input("Enter the name to delete: ")
        if name in students:
            del students[name]
            print("Deleted!")
        else:
            print("name not found!")
    elif choice == "5":
        break
    

