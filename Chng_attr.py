class Person:
    name = "Priyank"

    def change1(self, name):
        Person.name = name

    def change2(self, name):
        self.__class__.name = name

    @classmethod
    def change3(cls, name):
        cls.name = name

p1 = Person()
p1.change1("Disha")
print(p1.name)