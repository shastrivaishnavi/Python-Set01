def student():
    student1 = {"Maths": 90}
    student2 = {"Physics": 80}
    student3 = {"Chem": 100}

    marks = list(student1.values()) + list(student2.values()) + list(student3.values())
    highest = max(marks)

    if highest in student1.values():
        print("Student1 got highest:", highest)
    elif highest in student2.values():
        print("Student2 got highest:", highest)
    else:
        print("Student3 got highest:", highest)

student()