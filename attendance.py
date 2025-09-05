"""
TASK: Create an AttendanceRegister class.

Requirements:
1. The class should allow marking a student as present or absent.
2. Store attendance records in a dictionary where the student's name is the key.
3. Provide a method to check if a student was present or absent.
4. Provide a method to display the full register.

Example Usage:
    register = AttendanceRegister()
    register.mark_present("John")
    register.mark_absent("Mary")
    print(register.get_status("John"))   # "Present"
    print(register.show_register())      # {"John": "Present", "Mary": "Absent"}
"""
import datetime

class attendance:
    attendance_record = {}
    def __init__(self, name, lastname):
        self.name = name
        self.lastname = lastname
    def register_student(self):
        if self.name and self.lastname in self.attendance_record:
            return f"student: {self.name()}  {self.lastname()} is already registered"
        else:
            self.attendance_record[self.name] = self.lastname
            print(f"student: {self.name} {self.lastname} is registered")

            return self.attendance_record
    def mark_present(self):
        records = []
        self.attendance_record[self] = records
        today = str(datetime.date.today())
        if self.name not in self.attendance_record:
            return f"{self.name}: Not a registered student"    
        else:
            return f"{self.name}  {self.lastname} present {today}"
    def mark_absent(self):
        today = str(datetime.date.today())
        records = []
        self.attendance_record[self] = records
        if self.name not in self.attendance_record:
            return f"{self.name}: Not a registered student"
        elif self.name in self.mark_present(today()):
            return f"check again {self.name} is present"
        else:
            return f"{self.name}  {self.lastname} absent {today}"
    def show_status(self):
        return f"{self.name}'s  attendance record: {self.attendance_record}"    


kim = attendance("kim", "deb")
jon = attendance("joe", "loy")
jon.register_student()
kim.register_student()
jon.mark_present()
jon.show_status
print(kim.mark_present())
print(jon.show_status())