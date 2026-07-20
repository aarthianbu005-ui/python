'''print("Hello world")

# Take input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Calculations
add = num1 + num2
sub = num1 - num2
mul = num1 * num2
div = num1 / num2
mod = num1 % num2

# Print results
print("\nResults:")
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)
print("Modulus:", mod)

number = float(input("Enter a number: "))

square_root = number ** 0.5

print("Square root of", number, "is:", square_root)

base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))

area = 0.5 * base * height

print("Area of the triangle is:", area)

# Take input
a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))

# Apply formulas
formula1 = (a + b) ** 2   # (a+b)² = a² + 2ab + b²
formula2 = (a - b) ** 2   # (a-b)² = a² - 2ab + b²
formula3 = a**2 - b**2    # a² - b² = (a+b)(a-b)

# Print results
print("\nResults:")
print("(a + b)^2 =", formula1)
print("(a - b)^2 =", formula2)
print("a^2 - b^2 =", formula3)

# Take input from user
a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))

# Apply the formulas
formula1 = (a + b) ** 2   # (a+b)² 
formula2 = (a - b) ** 2   # (a-b)²
formula3 = a**2 - b**2    # a² - b²

# Print results
print("\nResults:")
print("(a + b)² =", formula1)
print("(a - b)² =", formula2)
print("a² - b² =", formula3)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swap: a =", a, "b =", b)

temp = a    # store a in temp
a = b       # put b in a
b = temp    # put temp in b

print("After swap: a =", a, "b =", b)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swap: a =", a, "b =", b)

a, b = b, a   # Pythonic way to swap

print("After swap: a =", a, "b =", b)

km = float(input("Enter distance in kilometers: "))

miles = km * 0.63

print(km, "kilometers =", miles, "miles")

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 1.8) + 32

print(celsius, "°C =", fahrenheit, "°F")

num = int(input("Enter a number: "))

last_digit = num % 10

print("Last digit of", num, "is:", last_digit)

num = int(input("Enter a number: "))

last_digit = abs(num) % 10   # abs() handles negative numbers

print("Last digit of", num, "is:", last_digit)

num = int(input("Enter a number: "))

last_two_digits = num % 100

print("Last two digits of", num, "is:", last_two_digits)

num = int(input("Enter a number: "))

last_two_digits = abs(num) % 100

# Add leading 0 if number is less than 10
print("Last two digits of", num, "is:", f"{last_two_digits:02d}")'''

num = int(input("Input an integer: "))

# Find the middle digit
# For 54623: 54623 // 100 = 546,  546 % 10 = 6
middle_digit = (num // 100) % 10

# Square it
square = middle_digit ** 2

print("Square of", middle_digit, "is:", square)
