
# WEEKLY PYTHON LEARNING EXERCISES
# Amazon ML Summer School 2026 - Challenge 1

print("===== WEEKLY PYTHON EXERCISES =====")

# 1. Check whether a number is positive, negative or zero
print("\n1. Positive, Negative or Zero")
num = int(input("Enter a number: "))

if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")
else:
    print("The number is Zero")


# 2. Check whether a number is odd or even
print("\n2. Odd or Even")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")


# 3. Find the largest among three numbers
print("\n3. Largest of Three Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number:", a)
elif b >= a and b >= c:
    print("Largest number:", b)
else:
    print("Largest number:", c)


# 4. Generate a multiplication table
print("\n4. Multiplication Table")
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 5. Sum of natural numbers
print("\n5. Sum of Natural Numbers")
n = int(input("Enter the limit: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum of natural numbers:", total)

print("\n===== ALL EXERCISES COMPLETED =====")
