from models.student import Student

class Validator:

    __studentList=[]

    
    def checkStudent(self,id,name):

        for obj in Validator.__studentList:
            if obj.id==id and obj.name==name:
                return True
            
    def changeValue(self,id,name,value,choice):

        
        for obj in Validator.__studentList:
            if obj.id == id and obj.name == name:

                if choice == 1:
                    obj.id = int(value)

                elif choice == 2:
                    obj.name = value

                elif choice == 3:
                    obj.age = int(value)

                elif choice == 4:
                    obj.std = int(value)

                elif choice == 5:
                    obj.gender = value

                return True
            
    def deleteStudent(self,id,name):

        for obj in Validator.__studentList:
            if obj.id==id and obj.name==name:
                Validator.__studentList.remove(obj)
                print("Student deleted successfully")
                return True
        print("Student not found")

    def updateStudent(self,id,name,value,choice):

        if self.checkStudent(id,name):
            print("Student found")
            self.changeValue(id,name,value,choice)
            print("Student updated successfully")
        else:
            print("Student not found")
    
    def searchStudent(self,id,name):

        for obj in Validator.__studentList:
            if obj.id==id and obj.name==name:
                print(f"Student found: {obj.name}, Age: {obj.age}, Standard: {obj.std}, Gender: {obj.gender}")
                return True
        print("Student not found")
    
    def viewAllStudents(self):

        if len(Validator.__studentList)==0:
            print("No students found")
        else:
            for obj in Validator.__studentList:
                print(f"ID: {obj.id}, Name: {obj.name}, Age: {obj.age}, Standard: {obj.std}, Gender: {obj.gender}")

    @property
    def studentList(self):
        return Validator.__studentList
    
    @studentList.setter
    def studentList(self, student):
        if isinstance(student, Student):
            if student not in Validator.__studentList:
                Validator.__studentList.append(student)
                print("Student added successfully")
            else:
                print("Student already exists")
        else:
            print("Invalid Student Object")





