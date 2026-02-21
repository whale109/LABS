# ==========================================
# LAB 4 - Python Solution
# Name:Wleed
# ==========================================

import os
import pyfiglet


# ==========================================
# PART 1 — Exception Handling
# ==========================================

print("\n===== Question 1: Exception Handling =====")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = num1 / num2

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Invalid input. Please enter numbers only.")

else:
    print("Result =", result)


# ==========================================
# Question 2 — Class Person
# ==========================================

print("\n===== Question 2: Person Class =====")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


p1 = Person("Ali", 20)
p1.age = 21
p1.display()


# ==========================================
# Question 3 — Inheritance
# ==========================================

print("\n===== Question 3: Inheritance =====")

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def add_bonus(self, bonus):
        self.salary += bonus

    def display(self):
        print("Name:", self.name)
        print("Total Salary:", self.salary)


m1 = Manager("Ali", 5000)
m1.add_bonus(1000)
m1.display()


# ==========================================
# Question 4 — Student Class with Validation
# ==========================================

print("\n===== Question 4: Student Class =====")

class Student:
    def __init__(self):
        try:
            self.name = input("Enter name: ")
            self.age = int(input("Enter age: "))

            if self.age < 0:
                raise ValueError

        except ValueError:
            print("Error: Age must be a positive number.")
            self.age = 0

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()
s1.display()


# ==========================================
# PART 2 — Working with OS & Folders
# ==========================================

print("\n===== Part A: Working with Folders =====")

main_folder = "lab_data"

if not os.path.exists(main_folder):
    os.mkdir(main_folder)

os.makedirs("lab_data/input", exist_ok=True)
os.makedirs("lab_data/output", exist_ok=True)
os.makedirs("lab_data/logs", exist_ok=True)

print("Folders created.")

print("\nContents of lab_data:")
for item in os.listdir("lab_data"):
    full_path = os.path.join("lab_data", item)

    if os.path.isfile(full_path):
        print(item, "- File")
    else:
        print(item, "- Directory")

# Rename logs → history
if os.path.exists("lab_data/logs"):
    os.rename("lab_data/logs", "lab_data/history")
    print("logs renamed to history")


# ==========================================
# Part B — Text Files
# ==========================================

print("\n===== Part B: Text Files =====")

notes_path = "lab_data/input/notes.txt"

with open(notes_path, "w") as f:
    f.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\n")

with open(notes_path, "r") as f:
    lines = f.readlines()

print("Total lines:", len(lines))

with open("lab_data/output/summary.txt", "w") as f2:
    f2.writelines(lines)

print("File copied to summary.txt")


# ==========================================
# Part C — pyfiglet
# ==========================================

print("\n===== Part C: pyfiglet =====")

ascii_text = pyfiglet.figlet_format("Ali")

with open("lab_data/output/ascii.txt", "w") as f:
    f.write(ascii_text)

print(ascii_text)


# ==========================================
# Part D — Cleanup
# ==========================================

print("\n===== Part D: Cleanup =====")

try:
    os.rmdir("lab_data/history")
    print("history folder deleted")
except:
    print("history folder not empty or not found")
