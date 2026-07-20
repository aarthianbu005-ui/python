'''num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 < num2:
    print(num1, "is the smallest number")
else:
    if num1 == num2:
        print("Both numbers are equal")
    else:
        print(num2, "is the smallest number")


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print("Largest number is:", num1)
elif num1 < num2:
    print("Largest number is:", num2)
else:
    print("Both numbers are equal")


num = int(input("Enter an integer: "))

if num < 0:
    abs_value = -num
else:
    abs_value = num

print("Absolute value is:", abs_value)


num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is an Even number")
else:
    print(num, "is an Odd number")


num = int(input("Enter a number: "))

if num % 5 == 0:
    print(num, "is a multiple of 5")
else:
    print(num, "is not a multiple of 5")


num = int(input("Enter a number: "))

if num % 10 == 0:
    print(num, "is a multiple of 10")
else:
    print(num, "is not a multiple of 10")


num = int(input("Enter a number: "))
abs_num = abs(num)  # handles negative numbers

if abs_num >= 10 and abs_num <= 99:
    print(num, "is a two-digit number")
else:
    print(num, "is not a two-digit number")


num = int(input("Enter a number: "))
abs_num = abs(num)

if abs_num >= 100 and abs_num <= 999:
    print(num, "is a three-digit number")
else:
    print(num, "is not a three-digit number")


num = int(input("Enter a number: "))

if num % 10 == 0:
    print(num, "ends with zero")
else:
    print(num, "does not end with zero")


num = int(input("Enter a number: "))

if num % 10 == 0:
    print(num, "ends with zero")
else:
    print(num, "does not end with zero")

num = int(input("Enter a number: "))
square = num ** 2

if square > 50:
    print("Square of", num, "is", square, "which is above 50")
elif square < 50:
    print("Square of", num, "is", square, "which is below 50")
else:
    print("Square of", num, "is exactly 50")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

difference = num1 - num2

if difference == 0:
    print("The difference is 0")
else:
    print("The difference is", difference, "and it is not 0")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

difference = num1 - num2

if difference == 0:
    print("The difference is 0")
else:
    print("The difference is", difference)
    

marks = int(input("Enter Computer Science marks: "))

if marks >= 50:
    print("Passed")
else:
    print("Failed")


num = int(input("Enter a number: "))

if num % 10 == 0:
    print(num, "is divisible by 10")
else:
    print(num, "is not divisible by 10")

num = int(input("Enter a two-digit number: "))
abs_num = abs(num)  # works for negative too

first_digit = abs_num // 10
second_digit = abs_num % 10

if first_digit > second_digit:
    print("Biggest digit is:", first_digit)
else:
    print("Biggest digit is:", second_digit)

choice = int(input("Enter your choice 1 or 2: "))

if choice == 1:
    print("The exam will be easy")
else:
    print("The exam will be difficult")

value = int(input("Enter value: "))

if value == 1:
    print("You can go out and play")
else:
    print("You cannot go out and play")'''

length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

if length == breadth:
    print("It's a Square")
else:
    print("It's a Rectangle")
    
