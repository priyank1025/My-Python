class Student:
    def __init__(self, maths, chem, phy):
        self.maths = maths
        self.chem = chem
        self.phy = phy
    
    @property
    def percentage(self):
        return str((self.maths + self.phy + self.chem)/3) + "%"

std1 = Student(75, 89, 78)
print(std1.percentage)

std1.chem = 73
print(std1.chem)
print(std1.percentage)