class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        sum = 0
        for val in self.marks:
            sum = sum + val
        print(sum/3)

s1 = Student("Priyank", [87, 78, 99])
print(s1.name)
s1.average()
