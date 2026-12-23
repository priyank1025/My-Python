class Result:
    @staticmethod
    def cgpa():
        print("CGPA : 7.9")

class Student(Result):
    def __init__(self, name):
        self.name = name

std1 = Student("Priyank")
std1.cgpa()