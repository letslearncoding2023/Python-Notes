# 1. Greeting Customer in Shop
# def greet_customer(name):
#     print("Welcome", name)

# greet_customer("Rahul")


# 2. ATM Balance Check
# def check_balance(balance):
#     print("Available Balance:", balance)

# check_balance(25000)

# 3. Food Bill Calculation
# def calculate_bill(price, quantity):
#     total = price * quantity
#     return total

# print(calculate_bill(200, 3))


# 4. Student Result System
# def result(marks):
#     if marks >= 40:
#         return "Pass"
#     else:
#         return "Fail"

# print(result(75))

# 5. Mobile Recharge
# def recharge(number, amount):
#     print("Recharge Successful")
#     print("Mobile:", number)
#     print("Amount:", amount)

# recharge("9876543210", 299)


# 6. Employee Salary Calculation
# def salary(hours, rate):
#     return hours * rate

# print("Salary:", salary(8, 500))


# 7. Online Login System
# def login(username, password):
#     if username == "admin" and password == "1234":
#         print("Login Successful")
#     else:
#         print("Invalid Login")

# login("admin", "1234")


# 8. Electricity Bill
# def electricity_bill(units):
#     return units * 8

# print("Bill:", electricity_bill(120))

# 9. Cab Fare Calculator
# def cab_fare(distance):
#     fare = distance * 15
#     return fare

# print("Total Fare:", cab_fare(10))


# 10. Voting Eligibility
# def check_vote(age):
#     if age >= 18:
#         return "Eligible"
#     else:
#         return "Not Eligible"

# print(check_vote(21))

# 11. Temperature Converter
# def celsius_to_fahrenheit(c):
#     return (c * 9/5) + 32

# print(celsius_to_fahrenheit(30))

# 12. Movie Ticket Booking
# def book_ticket(name, movie):
#     print(name, "booked ticket for", movie)

# book_ticket("Aman", "Avengers")


# 13. Password Strength Checker
# def password_check(password):
#     if len(password) >= 8:
#         return "Strong Password"
#     else:
#         return "Weak Password"

# print(password_check("python123"))


# 14. Shopping Discount System
# def discount(price):
#     if price > 5000:
#         return price - 500
#     return price

# print(discount(6000))


# 15. Train Ticket Price
# def train_ticket(adults, price):
#     return adults * price

# print(train_ticket(3, 250))


# 16. BMI Calculator
# def bmi(weight, height):
#     return weight / (height ** 2)

# print(bmi(70, 1.75))

# 17. Bank Interest Calculator
# def simple_interest(p, r, t):
#     return (p * r * t) / 100

# print(simple_interest(10000, 5, 2))


# 18. Product Stock Check
# def stock(quantity):
#     if quantity > 0:
#         return "In Stock"
#     else:
#         return "Out of Stock"

# print(stock(10))


# 19. Restaurant Order System
# def order(food):
#     print(food, "order placed successfully")

# order("Pizza")

# 20. Exam Percentage Calculator
# def percentage(total_marks, obtained_marks):
#     return (obtained_marks / total_marks) * 100

# print(percentage(500, 420))


# Bonus Example – Default Function Argument
# def course(name="Python"):
#     print("Selected Course:", name)

# course()
# course("MERN Stack")


# Bonus Example – Lambda Function
# square = lambda x: x * x

# print(square(6))


# Bonus Example – Recursive Function
# def countdown(n):
#     if n == 0:
#         print("Start")
#     else:
#         print(n)
#         countdown(n - 1)

# countdown(5)