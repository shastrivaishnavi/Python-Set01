# Store employees as follows:
employees = {
    101: ("Alice", 65000),
    102: ("Bob", 75000),
    103: ("Charlie", 54000),
    104: ("David", 88000)
}

# Write three functions:
#-------------------------

#def highest_salary(employees):

    


#def lowest_salary(employees)
    


def average_salary(employees):

    total =  sum(emp[1] for emp in employees.values())
    avg = total / len(employees)
    print("\nAverage Salary")
    print(avg)
    



average_salary(employees)


    