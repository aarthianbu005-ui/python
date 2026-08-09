a= int (input("ent er a number:"))

for i in range(1, a + 1):
    print(i, end=" ")

n=int (input("Enter a number:"))
for i in range(1<=n):
    while i<=n:
        print(i*2)
        i=i+1

n=int (input("Enter a number:"))
num=1
count=1
while count<=n:
    print(num, end=" ")
    num=num+2
    count=count+1
   
n = int(input("Enter N: "))
num = 3
count = 1
while count <= n:
    print(num, end=" ")
    num = num + 3
    count= count+1
   
n = int(input("Enter N: "))
num = 5
count = 1
while count <= n:
    print(num, end=" ")
    num = num + 5
    count= count+1 


n=int(input("Enter N:"))
num=2
count=1
while count<=n:
    print(num)
    num=num+2
    count=count+2
    
n = int(input("Enter N: "))
for i in range(2,n+2):
    if i%2 or i%3==0:
        print(i)
   
n = int(input("Enter N: "))
for i in range(2,n+2):
    if i%2==0 or i%5==0 or i%7==0:
        print(i)

num = int(input("Enter a number: "))
sum = 0
while num > 0:
    digit = num % 10
    sum = sum + digit
    num = num // 10
print("Sum of digits =", sum)

num=int(input("Enter a number: "))
c=0
while num > 0:
    num=num // 10
    c=c+1
print("Number of digits =", c)

num = int(input("Enter a number: "))
count = 0
for i in range(1, num + 1):
    if num % i == 0:
        count = count + 1
print("Number of factors =", count)

n = int(input("Enter a number: "))
for i in range(2, n + 1):
    prime = True
    for j in range(2, i):
        if i % j == 0:
            prime = False
            break
    if prime:
        print(i, end=" ")


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

val = 1

for i in range(1, min(num1, num2) + 1):
    if num1 % i == 0 and num2 % i == 0:
        val = i

print("Greatest Common Factor =", val)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

val = 1

for i in range(1, min(num1, num2) + 1):
    if num1 % i == 0 and num2 % i == 0:
        val = i

print("Greatest Common Factor =", val)


a=0
b=1
for i in range (10):
    if a<=50:
        print(a,end=" ")
        c=a+b
        a=b
        b=c


num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial =", fact)


n=int(input("enter a number of intiger:"))

even_sum=0
odd_sum=0
for i in range(n):
    num=int(input("enter a number:"))
    if n%2==0:
        even_sum = even_sum+num
    else:
        odd_sum = odd_sum+num

print("sum of even intiger1:",even_sum)
print("sum of odd intiger1:",odd_sum)
        

n = 152
n1 = n
n2 = n
c = 0
while n>0:
    n=n//10
    c+=1

s = 0
while n1>0:
    r = n1 % 10
    s = s + (r**c)
    n1 = n1//10
if n2==s:
    print(" armstrong number")
else:
    print("not an armstrong number")

