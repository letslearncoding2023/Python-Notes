# 1. Check Voting Eligibility

# age = int(input("Enter age: "))
# if age >= 18:
#     print("Eligible to vote")
    

# 2. Even or Odd

# num = int(input("Enter number: "))

# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")


# 3. Pass or Fail

# marks = int(input("Enter marks: "))
# if marks >= 40:
#     print("Pass")
# else:
#     print("Fail")

# 4. Grade System

# marks = int(input("Enter marks: "))

# if marks >= 90:
#     print("Grade A")
# elif marks >= 70:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")

# 5. Largest of Two Numbers

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# if a > b:
#     print("A is greater")
# else:
#     print("B is greater")

# 6. Positive, Negative, Zero

# num = int(input("Enter number: "))

# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# 7. Login System (Basic)

# username = input("Enter username: ")
# password = input("Enter password: ")

# if username == "admin" and password == "1234":
#     print("Login Successful")
# else:
#     print("Invalid Credentials")

# 8. ATM Withdrawal (Nested)

# balance = 5000
# amount = int(input("Enter amount: "))

# if amount <= balance:
#     if amount % 100 == 0:
#         print("Transaction Successful")
#     else:
#         print("Enter amount in multiples of 100")
# else:
#     print("Insufficient Balance")

# 9. Leap Year Check

# year = int(input("Enter year: "))

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("Leap Year")
# else:
#     print("Not Leap Year")

# 10. Discount Calculation

# amount = int(input("Enter amount: "))

# if amount > 5000:
#     print("20% Discount")
# elif amount > 2000:
#     print("10% Discount")
# else:
#     print("No Discount")

# 11. Check Driving License Eligibility

# age = int(input("Enter age: "))

# if age >= 18:
#     print("You can apply for license")
# else:
#     print("Not eligible")

# 12. Temperature Check

# temp = int(input("Enter temperature: "))

# if temp > 30:
#     print("Hot")
# elif temp >= 15:
#     print("Normal")
# else:
#     print("Cold")

# 13. Find Largest of Three Numbers

# a = int(input())
# b = int(input())
# c = int(input())

# if a > b and a > c:
#     print("A is largest")
# elif b > c:
#     print("B is largest")
# else:
#     print("C is largest")

# 14. Username Check (Nested)

# username = input("Enter username: ")

# if username == "admin":
#     password = input("Enter password: ")
#     if password == "1234":
#         print("Welcome Admin")
#     else:
#         print("Wrong Password")
# else:
#     print("User not found")

# 15. Electricity Bill

# units = int(input("Enter units: "))

# if units <= 100:
#     bill = units * 5
# elif units <= 200:
#     bill = units * 7
# else:
#     bill = units * 10

# print("Bill:", bill)

# 16. Student Scholarship

# marks = int(input("Enter marks: "))
# income = int(input("Enter family income: "))

# if marks >= 80:
#     if income < 300000:
#         print("Scholarship Granted")
#     else:
#         print("Not eligible due to income")
# else:
#     print("Low marks")

# 17. Online Order Delivery

# amount = int(input("Enter order amount: "))

# if amount > 500:
#     print("Free Delivery")
# else:
#     print("Delivery Charges Applied")

# 18. Password Strength Checker

# password = input("Enter password: ")

# if len(password) >= 8:
#     print("Strong Password")
# else:
#     print("Weak Password")

# 19. Movie Ticket Pricing

# age = int(input("Enter age: "))

# if age < 12:
#     print("Ticket: 100")
# elif age < 60:
#     print("Ticket: 200")
# else:
#     print("Ticket: 150")

# 20. Bank Loan Approval (Nested)

# salary = int(input("Enter salary: "))
# credit_score = int(input("Enter credit score: "))

# if salary > 30000:
#     if credit_score > 700:
#         print("Loan Approved")
#     else:
#         print("Low Credit Score")
# else:
#     print("Low Salary")