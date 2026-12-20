# Destructor in Python

This project demonstrates how to implement a **destructor** in Python using a simple class.

## 🚀 Overview

The program defines a class `Demo` with:

- A **constructor** `__init__` that initializes an instance variable and prints a message.
- A **destructor** `__del__` that prints a message when the object is destroyed.

## 🧠 Algorithm

1. Define a class named `Demo`.
2. Inside the class, define the `__init__` method:
   - Initialize an instance variable `status` with the value `"Alive"`.
   - Print the value of `status`.
3. Define the `__del__` method:
   - Print a message indicating the object is being destroyed.
4. Outside the class:
   - Create an instance of the `Demo` class.
   - Delete the object using the `del` keyword.
## Program

**Source File:** [destructor_demo.py](programs/destructor_demo.py)

```python
# Destructor in Python

class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Status:", self.status)

    def __del__(self):
        print("Object is being destroyed")

obj = Demo()
del obj
```

![destructor_demo.py Source Code](screenshots/destructor_demo_code.png)

## 🧪 Output

```text
Status: Alive
Object is being destroyed
```

## Result

The Python program demonstrating constructor (`__init__`) and destructor (`__del__`) behavior in class `Demo` was implemented, executed, and verified successfully.

![destructor_demo.py Execution Result](screenshots/destructor_demo_output.png)


