class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student")

s1 = Student("Priyank Parsai", 79)
print(s1.name, s1.marks)

s2 = Student("Disha Goswami", 97)
print(s2.name, s2.marks)

s3 = Student("Rishabh Chaudhary", 78)
print(s3.name, s3.marks)