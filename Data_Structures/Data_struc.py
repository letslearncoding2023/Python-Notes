# Real-Life Based Python Examples
# 1. Lists in Python (Real-Life Examples)

# shopping_cart = ["Milk", "Bread", "Butter"]

# print(shopping_cart)

# List Operations
# 1. Accessing Items (Customer checking products)
# shopping_cart = ["Milk", "Bread", "Butter"]

# print(shopping_cart[0])   # First product
# print(shopping_cart[1])   # Second product

# 2. Updating Items (Replacing wrong product)
# shopping_cart = ["Milk", "Bread", "Butter"]

# shopping_cart[1] = "Brown Bread"

# print(shopping_cart)


# 3. Adding Items (Customer adds more products)
# shopping_cart = ["Milk", "Bread"]

# shopping_cart.append("Eggs")

# print(shopping_cart)


# 4. Removing Items (Customer removes product)
# shopping_cart = ["Milk", "Bread", "Butter"]

# shopping_cart.remove("Bread")

# print(shopping_cart)


# List Methods (Real-Life Examples)
# append() → Add New Student
# students = ["Rahul", "Aman"]

# students.append("Priya")

# print(students)


# insert() → VIP Customer at Front
# queue = ["Customer1", "Customer2"]

# queue.insert(0, "VIP Customer")

# print(queue)

# pop() → Remove Last Order
# orders = ["Pizza", "Burger", "Pasta"]

# orders.pop()

# print(orders)

# sort() → Arrange Marks
# marks = [88, 45, 92, 67]

# marks.sort()

# print(marks)


# reverse() → Reverse Playlist
# songs = ["Song1", "Song2", "Song3"]

# songs.reverse()

# print(songs)

# List Comprehension (Real-Life Examples)
# Example 1: Student Roll Numbers
# roll_numbers = [x for x in range(1, 11)]

# print(roll_numbers)


# Example 2: Even Employee IDs
# employee_ids = [x for x in range(1, 21) if x % 2 == 0]

# print(employee_ids)


# Example 3: Product Prices with GST
# prices = [100, 200, 300]

# gst_prices = [price + 18 for price in prices]

# print(gst_prices)



# 2. Tuples in Python (Real-Life Examples)

# A Tuple stores fixed information that should not change.

# Real-Life Example: GPS Coordinates
# location = (28.7041, 77.1025)

# print(location)



# Tuple Operations
# Accessing Coordinates
# location = (28.7041, 77.1025)

# print(location[0])   # Latitude
# print(location[1])   # Longitude



# Combining Employee IDs
# team1 = (101, 102)
# team2 = (103, 104)

# all_members = team1 + team2

# print(all_members)



# Counting Products
# products = ("Laptop", "Mouse", "Keyboard")

# print(len(products))


# Immutability (Cannot Change)
# Real-Life Example: Aadhaar Number
# aadhaar = (123456789012,)

# # aadhaar[0] = 999999999999 ❌ Error



# 3. Sets in Python (Real-Life Examples)

# A Set stores unique values only.

# Real-Life Example: Unique Visitors
# visitors = {"Rahul", "Aman", "Rahul", "Priya"}

# print(visitors)

# Duplicate names are removed automatically.



# Set Operations
# 1. Union (All Students)
# python_students = {"Rahul", "Aman"}
# java_students = {"Priya", "Aman"}

# all_students = python_students | java_students

# print(all_students)


# 2. Intersection (Common Students)
# python_students = {"Rahul", "Aman"}
# java_students = {"Priya", "Aman"}

# common_students = python_students & java_students

# print(common_students)



# 3. Difference (Only Python Students)
# python_students = {"Rahul", "Aman"}
# java_students = {"Priya", "Aman"}

# print(python_students - java_students)


# Set Methods
# add() → Add New Course
# courses = {"Python", "Java"}

# courses.add("MERN")

# print(courses)


# remove() → Remove Employee
# employees = {"Rahul", "Aman", "Priya"}

# employees.remove("Aman")

# print(employees)


# discard() → Remove Safely
# employees = {"Rahul", "Priya"}

# employees.discard("Aman")

# print(employees)



# clear() → Clear Attendance
# attendance = {"Rahul", "Priya"}

# attendance.clear()

# print(attendance)



# 4. Dictionaries in Python (Real-Life Examples)

# A Dictionary stores data in key-value pairs.

# Real-Life Example: Student Information
# student = {
#     "name": "Rahul",
#     "age": 22,
#     "course": "Python"
# }

# print(student)


# Accessing Values
# student = {
#     "name": "Rahul",
#     "age": 22,
#     "course": "Python"
# }

# print(student["name"])
# print(student["course"])


# Updating Student Details
# student["age"] = 23

# print(student)


# Dictionary Methods
# keys() → Show All Fields
# print(student.keys())


# values() → Show All Values
# print(student.values())

# items() → Show Complete Data
# print(student.items())


# get() → Safe Access
# print(student.get("name"))


# update() → Update Information
# student.update({"city": "Delhi"})

# print(student)


# pop() → Remove Field
# student.pop("age")

# print(student)


# Nested Dictionaries (Real-Life Example)
# Company Employee Database
# company = {
#     "employee1": {
#         "name": "Rahul",
#         "department": "AI/ML",
#         "salary": 50000
#     },

#     "employee2": {
#         "name": "Priya",
#         "department": "Cyber Security",
#         "salary": 60000
#     }
# }

# print(company)


# Access Nested Dictionary
# print(company["employee1"]["department"])
# print(company["employee2"]["salary"])