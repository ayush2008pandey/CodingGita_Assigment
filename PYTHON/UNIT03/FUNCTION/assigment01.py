# question 01 
def display_welcome():
    print("================================")
    print("   Welcome to Python Programming")
    print("       Let's learn Functions!")
    print("================================")


display_welcome()
display_welcome()
display_welcome()



# question 02 


def display_student_card(name, age, course):
    print("===== STUDENT CARD =====")
    print("Name   :", name)
    print("Age    :", age)
    print("Course :", course)
    print("========================")


display_student_card("Rahul", 18, "B.Tech")

# question 03 

def calculate_square(number):
    print(f"Square: {number**2}")
calculate_square(3)


def calculate_cube(number):
    print(f"Cube: {number*4}")
calculate_cube(4)


def calculate_double(number):
    print(f"Double: {number+number}")
calculate_double(5)


# question 04

 

def calculate_simple_interest(principal, rate, time):
    si = (principal * rate * time) / 100
    amount = principal + si

    print("Principal:", principal)
    print("Rate:", str(rate) + "%")
    print("Time:", time, "years")
    print("Simple Interest:", int(si) if si.is_integer() else si)
    print("Total Amount:", int(amount) if amount.is_integer() else amount)

 
calculate_simple_interest(5000, 5, 2)



# question 05 

def check_even_odd(number):
    if number%2==0:
        print(f"{number} id an even number")
    else:
        print(f"{number} is an odd number")

check_even_odd(9)


# question 06 

def find_largest(number_1 , number_2):
    if number_1>number_2:
        # print("largest number",number_1)
        return number_1
    else:
        return  number_2
        # print("Largest number", number_2)

result = find_largest(25,40)
print("largest number:", result)



# question 07 




def celsius_to_fahrenheit(celsius):
    return (9 / 5) * celsius + 32

def fahrenheit_to_celsius(fahrenheit):
    return (5 / 9) * (fahrenheit - 32)


fahrenheit = celsius_to_fahrenheit(0)
print(fahrenheit)


celsius = fahrenheit_to_celsius(98.6)
print(celsius)


# question 08 

def calculate_sum_1(a, b):
    print(a + b)


def calculate_sum_2(a, b):
    return a + b


# Test Case 1
result1 = calculate_sum_1(10, 20)
result2 = calculate_sum_2(10, 20)

print("Result from first function:", result1)
print("Result from second function:", result2)


# Additional Test Case 2
result3 = calculate_sum_1(5, 7)
result4 = calculate_sum_2(5, 7)

print("Result from first function:", result3)
print("Result from second function:", result4)


# Additional Test Case 3
result5 = calculate_sum_1(100, 250)
result6 = calculate_sum_2(100, 250)

print("Result from first function:", result5)
print("Result from second function:", result6)

# Answers:
# 1. Which function returns a value?
#    calculate_sum_2() returns a value using the return statement.
#
# 2. Why does the first variable contain None?
#    calculate_sum_1() only prints the result and does not return anything.
#    In Python, a function that does not explicitly return a value
#    automatically returns None.
#
# 3. Can the value displayed by print() be directly stored as the function's return value?
#    No. print() only displays output on the screen. To store a value,
#    the function must use the return statement.



# question 09 

def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
    total_marks  = mark_1+mark_2+mark_3+mark_4+mark_5
    percentage = (total_marks/500)*100
    return total_marks , percentage

total_marks, percentage = calculate_result(75, 80, 65, 90, 70)
print(f"total: {total_marks}")
print(f"Percentage: {percentage}")

# question 10 

def reactrangle_details(length,breadth):
    Area  = length*breadth
    Perimeter = 2*(length+breadth)
    return Area , Perimeter
Area, Perimeter = reactrangle_details(10, 5)

print(f"Area: {Area}")
print(f"Perimeter: {Perimeter}")


# question 11

def greet_user(name, message="Welcome to Python!"):
    print(f"Hello {name}!")
    print(name,message)

greet_user("Rahul", "Good Morning!")
greet_user("Rahul", "Good Morning!")
greet_user("Aman", message="Keep Learning!")


# question 12

def calculate_electricity_bill(units, rate=7):
    Bill = units * rate
    return Bill
bill_1 = calculate_electricity_bill(100)
bill_2 = calculate_electricity_bill(100, 8)
bill_3 = calculate_electricity_bill(rate=6, units=100)

print(f"Bill1: {bill_1}")
print(f"BIll 2: {bill_2}")
print(f"Bill 3: {bill_3}")



# question 13

def calculate_salary(basic_salary, bonus=2000, deduction=500):
    Final_salary = basic_salary +bonus+ deduction
    return Final_salary

print(calculate_salary(25000))
print(calculate_salary(25000, 3000))
print(calculate_salary(25000, 3000, 1000))
print(calculate_salary(basic_salary=25000, deduction=800, bonus=4000))


# question 14 
number = int(input("enter numbet to count: "))
def count_digits(number):
     
    if number == 0 :
        return 1
    number = abs(number)
    count = 0
    while number > 0 :
        number //= 10
        count+=1
    return count
count = count_digits(number)
print( "total digits:",count)


# question 15 

number= int(input("enter no: "))
def sun_of_digits (number):
    if number<0:
        number=-number
    count = 0 
    while number> 0 :
        last = number%10
        count += last
        number = number//10
        
    return count
count = sun_of_digits(number)
print("sum of digits ", count)


# question 16 


number = int(input("enter no: "))
def reverse_number(number):
    rev = 0
    while number>0 :
        digit = number%10
        rev =rev*10+digit
        number = number//10
    return rev

rev = reverse_number(number)
print("reverse no:",rev)


# question 17


number = int(input("enter no:"))

def is_palindrome(number):
    original=number
    rev = 0 
    while number>0:
        digit = number%10
        rev = rev*10+digit
        number = number//10
    return rev == original

result = is_palindrome(number)
if result:
    print( "the no is palendrome")

else:
    print( "the no is not palendrome")



# question 18 
number - int(input("enter no: "))
def is_prime(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True



result = is_prime(number)

if result:
    print("The number is prime.")
else:
    print("The number is not prime.")

# question 19 


def display_primes(start, end):
    count = 0

    print("Prime numbers:", end=" ")

    for num in range(start, end + 1):
        if num <= 1:
            continue

        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, end=" ")
            count += 1

    print()
    print("Total prime numbers:", count)

display_primes(10, 30)


# question 20 

def display_student_report(name, mark_1, mark_2, mark_3):
    total_marks = mark_1+mark_2+mark_3
    percentage = (total_marks/300)*100
    if percentage>=40:
        result= "PASS"
    else:
        result = "FAIL"


    print(f"Total :{total_marks}/300")
    print(f"Percentage :{percentage}%")
    print(f"Result :{result} ")
display_student_report("Rahul", 75, 80, 65)