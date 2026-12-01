# question 01 

def show_details(name, age):
    print("Name:", name)
    print("Age:", age)


show_details("Riya", 19)
show_details("Aman", 20)

# output 
#Name: Riya
# Age: 19
# Name: Aman
# Age: 20 

# question 02 

def calculate_sum(a, b):
    return a + b


answer = calculate_sum(12, 8)
print("Answer:", answer)
print(calculate_sum(5, 7))

# output 
# Answer: 20
# 12

# question 03

def multiply(a, b):
    result = a * b
    return result


multiply(4, 5)
print("Function completed")


# output
# 20
# Function completed


# question 04

def square(number):
    return number * number


result = square(5)
final_result = result + 10

print(result)
print(final_result)

# 25
# 35

# question 05

def calculate(number):
    return number + 5, number * 2


first, second = calculate(10)

print(first)
print(second)
print(first + second)

# 15
# 20
# 35


# question 06 

def get_price(price, quantity):
    return price * quantity


bill_1 = get_price(50, 3)
bill_2 = get_price(20, 4)

print("Bill 1:", bill_1)
print("Bill 2:", bill_2)
print("Total:", bill_1 + bill_2)

# output
# Bill 1: 150
# Bill 2: 80
# Total: 230


# question 07


def add(a, b):
    return a + b


def double(number):
    return number * 2


answer = double(add(5, 3))
print(answer)

# output 
# 16



# question 08



def rectangle(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter


a, p = rectangle(6, 4)

print("Area:", a)
print("Perimeter:", p)

# output 
# Area: 24
# Perimeter: 20



# question 09

def get_discount(price):
    return price * 10 / 100


discount = get_discount(500)
final_price = 500 - discount

print("Discount:", discount)
print("Final price:", final_price)
print("Double discount:", discount * 2)


# output 
# Discount: 50.0
# Final price: 450.0
# Double discount: 100.0


# question 10 

def first_function(number):
    print(number * 2)


def second_function(number):
    return number * 2


result_1 = first_function(6)
result_2 = second_function(6)

print("First result:", result_1)
print("Second result:", result_2)

# output 
# 12
# First result: none
# Second result: 12


# question 11

def greet(name, message="Welcome"):
    print(message, name)


greet("Rohan")
greet("Meera", "Good Morning")

# output 
# Welcome Rohan
# Good Morning Meera


# question 12

def calculate_bill(units, rate=5):
    return units * rate


print(calculate_bill(10))
print(calculate_bill(10, 8))
print(calculate_bill(5))

# output 
# 50
# 80
# 25



# question 13


def calculate_salary(basic, bonus=1000, deduction=500):
    return basic + bonus - deduction


print(calculate_salary(20000))
print(calculate_salary(20000, 3000))
print(calculate_salary(20000, 3000, 1000))
# 20500
# 22500
# 22000


# question 14 

def calculate_total(price, quantity=2):
    total = price * quantity
    return total


amount = calculate_total(150)
print(amount)

amount = calculate_total(150, 4)
print(amount)

# 300
# 600



# question 15

def make_message(name, course="Python", institute="ABC College"):
    return name + " is learning " + course + " at " + institute


print(make_message("Asha"))
print(make_message("Kabir", "Java"))
print(make_message("Neha", "C++", "XYZ Institute"))


# Asha is learning Python at ABC College
# Kabir is learning Java at ABC College
# Neha is learning C++ at XYZ Institude



# question 16 

def student(name, age, course):
    print(name)
    print(age)
    print(course)


student(age=18, course="B.Tech", name="Arjun")


# Arjun
# 18
# B.Tech


# question 17

def calculate(a, b, c):
    return a + b * c


print(calculate(c=4, a=2, b=3))
print(calculate(b=5, c=2, a=10))


# 14
# 20



# question 18

def calculate_amount(price, quantity, discount):
    total = price * quantity
    return total - discount


amount = calculate_amount(discount=50, quantity=3, price=200)
print("Payable amount:", amount)


# Payable amount : 550


# question 19


def order(item, quantity=1, price=100):
    return quantity * price


print(order("Pen"))
print(order("Notebook", 3))
print(order("Bag", 2, 500))


# 100
# 300
# 1000


# question 20 


def introduce(name, age, city):
    print(name, "is", age, "years old and lives in", city)


introduce("Rahul", city="Ahmedabad", age=19)

# Rahul is 19 years old and lives in Ahmedabad


# question 21 


def calculate_sum(a, b):
    return a + b

num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))

result = calculate_sum(num_1, num_2)
print("Sum:", result)



# question 22

def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(50,4)
print("Total:", total)


# question 23


def calculate_square(number):
    return (number * number)

result = calculate_square(6)
print("Square:", result)


# question 24

def calculate_price(price ,quantity=1):
    return price * quantity

print(calculate_price(100))
print(calculate_price(100, 3))



# question 25

def calculate_total(price, quantity):
    return price * quantity

result = calculate_total(price=80, quantity=5)
print("Total:", result)


# question 26

def display_student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

display_student(name="Riya", age=19, course="B.Tech")



# question 27

def calculate_bill(amount, tax=5):
    tax_amount = amount * tax / 100
    return amount + tax_amount

print("Bill:", calculate_bill(1000))




# question 28 


def calculate_final_price(price, discount):
    discount_amount = price * discount / 100
    return price - discount_amount

price = 1000
discount = 10

result = calculate_final_price( price,discount)
print("Final price:", result)



# question 29

def calculate_delivery(amount, delivery_charge=40):
    return amount + delivery_charge

total = calculate_delivery(amount=500)
print("Final amount:", total)


# question 30


def calculate_marks(mark_1, mark_2, mark_3):
    total = mark_1 + mark_2 + mark_3
    average = total / 3
    return total, average

total, average= calculate_marks(70, 80, 90)

print("Total:", total)
print("Average:", average)


# question 31

def calculate_bill(price,quantity):
    total_bill = price * quantity
    return total_bill
print(calculate_bill)


# question 32
total_minutes = int(input("enter minutes: "))
def convert_time(total_minutes):
    hour = total_minutes//60
    minutes = total_minutes%60
    return hour , minutes
hour,minutes =convert_time(total_minutes)
print("Hours:",hour)
print("Minutes:",minutes)



# question 33

def calculate_marks(mark_1, mark_2, mark_3):
    total_marks = mark_1+mark_2+mark_3
    average_marks = total_marks/3
    return total_marks , average_marks
total_marks , average_marks = calculate_marks(70,80,90)
print("Total marks:",total_marks)
print("Average_marks:",average_marks)



# question 34

def calculate_final_price(price, discount):
    discount_amount = (price*discount)/100
    final_price = price- discount_amount
    return discount_amount , final_price
Discount_Amount , Final_Price = calculate_final_price(1000,10)
print("Discount:",Discount_Amount)
print("Final Price:",Final_Price) 


# question 35

def calculate_ticket_price(number_of_tickets, price_per_ticket=200):
    total_ticket_price = number_of_tickets*price_per_ticket
    print(total_ticket_price)

calculate_ticket_price()
calculate_ticket_price(price_per_ticket=250)


# question 36 

def calculate_salary(basic_salary, bonus=1500, deduction=500):
    final_salary = basic_salary+bonus -deduction
    print("final salary",final_salary)

calculate_salary(20000)
calculate_salary(25000,3000)
calculate_salary(30000,4000,1000)


# question 37
def display_profile(name, age, city, course):
    print("--------- STUDENT PROFILE ---------")
    print("Name   :", name)
    print("Age    :", age)
    print("City   :", city)
    print("Course :", course)
    print("-----------------------------------")
    print()


display_profile(name="Riya", age=18, city="Ahmedabad", course="B.Tech")


display_profile(city="Surat", course="BCA", name="Aman", age=20)


display_profile(course="B.Sc", age=19, name="Neha", city="Vadodara")


# question 38 


def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
    print("----- RECHARGE DETAILS -----")
    print("Customer     :", customer_name)
    print("Amount       :", amount)
    print("Validity     :", validity, "days")
    print("Data per Day :", data_per_day, "GB")
    print("----------------------------")
    print()


recharge_details("Rohan", 299)

recharge_details("Priya", 399, 56)


recharge_details("Aman", 199, data_per_day=2.0)


recharge_details(validity=84, amount=599, customer_name="Neha")



# question 39


def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
    item_cost = price_per_item*quantity
    final_amount = item_cost +delivery_charge

    return item_cost , final_amount
item_cost , final_cost= create_order("pen" , 5)
print("Expected item cost:",item_cost)
print("Expected final item cost",final_cost)



# question 40 

def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
    discount_amount = (base_fee*discount)/100
    fee_after_discount = base_fee - discount_amount
    final_payable_fee = fee_after_discount+registration_charge

    return discount_amount , fee_after_discount , final_payable_fee 

Expected_discount , Expected_payable_fee = calculate_course_fee("Python", 10000)
print(Expected_discount)
print(Expected_payable_fee)

