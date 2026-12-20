# # Constructors in Python: Welcome Message with Student Name

## 🎯 Aim
To write a Python program that creates a **Student** class with a **default constructor** and a method to display a welcome message along with the student’s name provided by the user.

## 🧠 Algorithm
1. **Get user input**: Accept the student's name from the user.
2. **Define the class**: Create a class `Student` with a default constructor (`__init__`).
3. **Default Constructor**: In the constructor, assign the user input (student name) to an instance variable `self.a`.
4. **Display Message**: Define a method `show` that prints "This is non-parameterized constructor" and a welcome message with the student’s name.
5. **Execute the Program**: Instantiate the `Student` class and call the `show` method.

## 🧾 Program

**Source File:** [student_constructor.py](programs/student_constructor.py)

```python
# Constructors in Python: Welcome Message with Student Name

student_name = input("Enter the student's name: ")

class Student:
    def __init__(self):
        self.a = student_name

    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)

s = Student()
s.show()
```

![student_constructor.py Source Code](screenshots/student_constructor_code.png)

## Output

```text
Enter the student's name: Shreeram
This is non-parameterized constructor
Welcome, Shreeram
```

## Result

The Python program defining the `Student` class with a non-parameterized constructor `__init__` and `show()` method was implemented, executed, and verified successfully.

![student_constructor.py Execution Result](screenshots/student_constructor_output.png)

