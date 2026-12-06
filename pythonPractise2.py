from math import isqrt
def is_prime(num):
    if num<2:
        return False
    for i in range(2,isqrt(num)+1):
        if num%i==0:
            return False
    return True

def is_even(num):
    if num%2!=0:
        return False
    return True

# -------------------------------------------
def factorial(num):
    return 1 if num==0 else num*factorial(num-1)
# -------------------------------------------
def is_palindrome(num):
    return str(num)==str(num)[::-1]
# -------------------------------------------
def is_fibonacci(num):
    a,b=0,1
    while b<num:
        a,b=b,a+b
    return b==num

# -------------------------------------------
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return n>=0 and sum(int(d)**power for d in digits) == n
rt = is_armstrong(153) # true
print(f"'hello' {rt} ") 
# -------------------------------------------
def is_eligible(age):
    if age<18:
        raise ValueError("Age must be at least 18 or above to be eligible")
    print("You are eligible")
is_eligible(20)
# ------------Decorator Example----------------
def logger(func):
    def wrapper(*args):
        print("Calling", func.__name__)
        return func(*args)
    return wrapper

@logger
def add(a, b):
    return a + b

@logger
def greet(name):
    return f"Hi {name}"

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e1 = Employee("Satya", 150000)
print(f"""{e1.name} will get a job offer of 16LPA by november 2026 :) 
                        congratulations monthly salary {e1.salary}/- !!""")



# add(2,3)
# print(add(2,3))
# print(greet("KING"))
# print(f"{is_palindrome(404)} <------> {is_palindrome(123)}")
# print(f"{factorial(5)} <------> {factorial(0)}")
print(f"{is_fibonacci(13)} <------> {is_fibonacci(14)}")
# print(f"{is_prime(11)} <------> {is_prime(4)}")
# print(f"{is_even(1)} <------> {is_even(7)}")