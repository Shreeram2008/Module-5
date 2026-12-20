# Hierarchical Inheritance in Python

class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def getName(self):
        return self.name
    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department
    def getEmployeeDetails(self):
        return f"Name: {self.getName()}, Age: {self.getAge()}, ID: {self.employee_id}, Dept: {self.department}"

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease
    def getPatientDetails(self):
        return f"Name: {self.getName()}, Age: {self.getAge()}, ID: {self.patient_id}, Disease: {self.disease}"

e = Employee(input("Employee Name: "), int(input("Employee Age: ")), input("Employee ID: "), input("Department: "))
p = Patient(input("Patient Name: "), int(input("Patient Age: ")), input("Patient ID: "), input("Disease: "))
print("Employee Details ->", e.getEmployeeDetails())
print("Patient Details ->", p.getPatientDetails())
