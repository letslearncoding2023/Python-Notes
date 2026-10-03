# hello bhai we are learnng about python 


# 1. Print Student Names (for loop)
# students = ["Rahul", "Aman", "Priya", "Neha"]

# for student in students:
#     print(student)

# 2. ATM Password Retry (while loop)
# correct_pin = "1234"
# pin = ""

# while pin != correct_pin:
#     pin = input("Enter ATM PIN: ")

# print("Login Successful")

# 3. Print Table of 5 (for loop)
# for i in range(1, 11):
#     print("5 x", i, "=", 5 * i)

# 4. Mobile Battery Charging (while loop)
# battery = 20

# while battery < 100:
#     print("Charging...", battery, "%")
#     battery += 20

# print("Battery Full")

# 5. E-Commerce Product Categories (Nested Loop)
# categories = ["Electronics", "Clothes"]

# products = [
#     ["Mobile", "Laptop"],
#     ["Shirt", "Jeans"]
# ]

# for i in range(len(categories)):
#     print(categories[i])

#     for item in products[i]:
#         print(item)

# 6. Stop Searching Product (break)
# products = ["Shoes", "Watch", "Laptop", "Phone"]

# for item in products:
#     if item == "Laptop":
#         print("Laptop Found")
#         break

#     print("Searching...")

# 7. Skip Out of Stock Products (continue)
# products = ["Laptop", "Out", "Phone", "Out", "Tablet"]

# for item in products:
#     if item == "Out":
#         continue

#     print("Available:", item)

# 8. Empty Feature Placeholder (pass)
# for i in range(5):
#     pass


# 9. Employee Attendance System
# employees = ["Aman", "Ravi", "Sohan"]

# for emp in employees:
#     print(emp, "Present")

# 10. Password Validation System
# password = ""

# while len(password) < 6:
#     password = input("Enter Password: ")

# print("Password Accepted")

# 11. Cinema Seat Booking (Nested Loop)
# for row in range(1, 4):
#     for seat in range(1, 6):
#         print("Row", row, "Seat", seat)

# 12. Stop Bus at Destination (break)
# stops = ["Delhi", "Noida", "Faridabad", "Gurgaon"]

# for stop in stops:
#     print("Bus reached:", stop)

#     if stop == "Faridabad":
#         print("Destination Reached")
#         break

# 13. Skip Invalid Marks (continue)
# marks = [80, -1, 75, -1, 90]

# for mark in marks:
#     if mark == -1:
#         continue

#     print("Valid Marks:", mark)

# 14. Grocery Billing System
# items = ["Rice", "Milk", "Sugar"]

# for item in items:
#     print("Added to bill:", item)


# 15. Water Tank Filling (while loop)
# water = 0

# while water < 100:
#     print("Tank Filling:", water, "Liters")
#     water += 25

# print("Tank Full")

# 16. Online Quiz System (break)
# questions = 5

# for i in range(1, questions + 1):
#     answer = input("Type quit to exit: ")

#     if answer == "quit":
#         print("Quiz Ended")
#         break

#     print("Next Question")

# 17. Restaurant Table Arrangement (Nested Loop)
# for floor in range(1, 3):
#     print("Floor:", floor)

#     for table in range(1, 6):
#         print("Table", table)

# 18. Skip Spam Emails (continue)
# emails = ["hello@gmail.com", "spam", "test@gmail.com"]

# for email in emails:
#     if email == "spam":
#         continue

#     print("Inbox:", email)


# 19. Traffic Signal System (while loop)
# signal = 1

# while signal <= 3:
#     print("Signal Number:", signal)
#     signal += 1


# 20. School Result System (Nested Loop + break)
# students = ["Aman", "Ravi"]

# marks = [
#     [80, 70, 90],
#     [40, 20, 10]
# ]

# for i in range(len(students)):
#     print("Student:", students[i])

#     for mark in marks[i]:
#         if mark < 33:
#             print("Failed")
#             break

#         print("Marks:", mark)