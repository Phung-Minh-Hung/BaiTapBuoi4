class Person :
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"tôi là:{self.name},hiện nay{self.age} tuổi")
class Student(Person):
    def __init__(self,name,age,student_id):
        super().__init__(name, age) 
        self.student_id = student_id

    def study(self):
        print(f"Sinh viên {self.name} (MSSV: {self.student_id})")

sv = Student("Hưng", 22, "23110331")
sv.introduce() 
sv.study()