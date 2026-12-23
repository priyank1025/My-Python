class Student:
    name = "Priyank Parsai"

class Year:
    year = "4th Year"

class College(Student, Year):
    college_name = "IPS Academy"

std1 = College()

print(std1.name)
print(std1.year)
print(std1.college_name)