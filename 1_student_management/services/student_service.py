from models.student import Student
from utils.validator import Validator

class Service:
 
    parameter = {1:"id",2:"name",3:"age",4:"std",5:"gender"} 

    def getStudentDetials(self):

        id = input("Enter id of student : ")
        name = input("Enter name: ")
        return id,name
    
    def addstudent(self):

        id,name = self.getStudentDetials()
        age=input("Enter age: ")
        std=input("Enter standard: ")
        gender=input("Enter gender: ")
        student=Student(id,name,age,std,gender)

        validator=Validator()
        validator.studentList=student
        
    def updatestudent(self):

        id,name = self.getStudentDetials()

        print("Which you want to update?")

        for item in Service.parameter:
            print(f"{item}.{Service.parameter[item]}")
        
        choice = int(input("Enter your choice: "))

        value = input(f"Enter new {Service.parameter[choice]}: ")


        validate = Validator()
        validate.updateStudent(id,name,value,choice)
    
    def deletestudent(self):

        id,name = self.getStudentDetials()

        validate = Validator()
        validate.deleteStudent(id,name)

    def searchstudent(self):

        id,name = self.getStudentDetials()

        validate = Validator()
        validate.searchStudent(id,name)

    def viewallstudents(self):

        validate = Validator()
        validate.viewAllStudents()

    def start(self):
        
        while True:
            service={1:"Add Student",2:"Update Student",3:"Delete Student",4:"Search Student",5:"View All Students"}

            for item in service:
                print(f"{item}.{service[item]}")

            choice=int(input("Enter your choice: "))

            try:
                getattr(self, service[choice].replace(" ", "").lower())()
            except (KeyError, AttributeError):
                print("Invalid choice. Please try again.")
