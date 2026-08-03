# # Create an empty list
# fruits = []

# # Take input for 7 fruits
# for i in range(7):
#     fruit = input(f"Enter fruit {i + 1}: ")
#     fruits.append(fruit)

# # Display the list of fruits
# print("List of fruits:")
# print(fruits)


# l = [2, 3, 4, 5]

# print(sum(l))


# square
# num = int(input("Enter a number: "))

# square = num * num

# print("Square of", num, "is", square)


# Average
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))


# average = (num1 + num2) / 2

# print("Average =", average)


# String Double Space
# text = input("Enter a string: ")

# if "  " in text:
#     print("Double spaces found.")
# else:
#     print("No double spaces found.")



# text = input("Enter a string: ")

# text = text.replace("  ", " ")
# print("Updated string:")
# print(text)



# Touple
# t = (10, 20, 30, 40)

# print(type(t))



# t = (1, 2, 3)

# print("Original tuple:", t)
# print("Data type:", type(t))

# t[0] = 10



# Dictionary
# d = {}

# d[input("Friend 1 Name: ")] = input("Favorite Language: ")
# d[input("Friend 2 Name: ")] = input("Favorite Language: ")
# d[input("Friend 3 Name: ")] = input("Favorite Language: ")
# d[input("Friend 4 Name: ")] = input("Favorite Language: ")

# print(d)


# Find names list
# names = ["Tulsi", "Trupti", "Sona", "Mona"]

# name = input("Enter name: ")

# print(name in names)



# Marks
# marks = int(input("Enter marks: "))

# if marks >= 90:
#     print("Grade: EX")
# elif marks >= 80:
#     print("Grade: A")
# elif marks >= 70:
#     print("Grade: B")
# elif marks >= 60:
#     print("Grade: C")
# elif marks >= 50:
#     print("Grade: D")
# else:
#     print("Grade: Fail")



# def avg():
#     a = int(input("enter the no.:"))
#     b = int(input("enter the no.:"))
#     c = int(input("enter the no.:"))

#     avgnum=(a+b+c)/3
#     print(avgnum)
# avg()


# def goodDay(name, ending):
#     print("Good Day, " + name)
#     print(ending)
#     return "ok"

# a = goodDay("Tulsi", "Thank You")
# print(a)


# f = open("demo.txt", "r")
# data = f.read()
# print(data)
# f.close()   



# f = open("demo.txt", "a")
# f.write("\nHello Tulsi")
# print("Data appended successfully")
# f.close()


# f= open("demo.txt","r")
# data = f.read()
# print(data)
# f.close()

# f = open("message.txt", "r")
# data = f.read()

# if "hello" in data:
#     print("Found")
# else:
#     print("Not Found")

# f.close()



# import os

# os.mkdir("Tables")

# for i in range(2, 21):
#     f = open("Tables/Table" + str(i) + ".txt", "w")

#     for j in range(1, 11):
#         f.write(str(i) + " x " + str(j) + " = " + str(i*j) + "\n")

#     f.close()

# print("Done")


# f = open("message.txt", "r")
# data = f.read()
# f.close()

# data = data.replace("hello", "#####")

# f = open("message.txt", "w")
# f.write(data)
# f.close()

# print("Word replaced successfully")



# f = open("log.txt", "r")
# data = f.read()

# if "python" in data:
#     print("Python found")
# else: 
#     print("Python not found")

# f.close()



# try:
#     value=int(input("Enter a number:"))
#     result =100/value
#     print(result)

# except ValueError:
#     print("Invalid input: not a number")

# except ZeroDivisionError:
#     print("Cannot divide by zero")



# files = ["1.txt", "2.txt", "3.txt"]

# for file in files:
#     try:
#         f = open(file, "r")
#         print(f"{file} opened successfully.")
#         f.close()
#     except FileNotFoundError:
#         print(f"{file} is not present.")
        
# print("Program continues running...")


# try:
#     a = int(input("Enter first number (a): "))
#     b = int(input("Enter second number (b): "))

#     print("Result:", a / b)

# except ZeroDivisionError:
#     print("cannot divide by zero")

# print("End of Program")




# marks = {
#     "Tulsi": 85,
#     "Trupti": 90,
#     "Sona": 78,
#     "Mona": 92
# }

# try:
#     name = input("Enter student name: ")
#     print("Marks:", marks[name])

# except KeyError:
#     print("Student not found.")




# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     result = a / b

# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# else:
#     print("Result:", result)

# finally:
#     print("Exception handling complete.")



    
# class Employee:
#     Language = "Python"
#     salary=50000;

# Tulsi = Employee()
# Tulsi.name = "Trupti"

# print(Tulsi.name, Tulsi.Language, Tulsi.salary)


# Sona=Employee()
# Sona.name="Mona"

# print(Sona.name, Sona.Language, Sona.salary)

# @staticmethod
# def great():
#     print("Good Morning")

#     Tulsi = Employee()


# class Programmer:
#     company = "Microsoft"

# p1 = Programmer()
# p1.name = "Tulsi"

# p2 = Programmer()
# p2.name = "Trupti"

# print(p1.name, "works at", p1.company)
# print(p2.name, "works at", p2.company)





# class Calculator:
#     pass

# c = Calculator()

# num = 9

# print("Square =", num * num)
# print("Cube =", num * num * num)
# print("Square Root =", num ** 0.5)



# class Calculator:
#     @staticmethod
#     def greet():
#         print("Hello User")

# Calculator.greet()

# num = 9

# print("Square =", num * num)
# print("Cube =", num * num * num)
# print("Square Root =", num ** 0.5)



# class Car:
#     pass

# c1 = Car()
# c1.brand = "Toyota"
# c1.model = "Fortuner"

# c2 = Car()
# c2.brand = "Honda"
# c2.model = "City"

# print(c1.brand, c1.model)
# print(c2.brand, c2.model)                      


# class Employee:
#     a=1
#     class programmer(Employee):
#         b=2
#         class Manager(programmer):
#             c=3

#             xyz=Employee()
#             print(xyz.a)

#             xyz=programmer()
#             print(xyz.a, xyz.b)


# class Student:
#     def __init__(self, name, roll_number):
#         self.name = name
#         self.roll_number = roll_number

#     def display(self):
#         print("Name:", self.name)
#         print("Roll Number:", self.roll_number)

# s1 = Student("Tulsi", 40)
# s1.display()



def decorator(func):
    def wrapper():
        print("Transaction Completed")
        return wrapper

    @decorator
    def hello():
        print("......Executing all strps of transaction......")
        hello()