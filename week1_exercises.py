
# Exercise 1: Variables and Data Types
name = "Logesh"
age = 20
height = 172.0

print("Name:", name)
print("Age:", age)
print("Height:", height)


# Exercise 2: Even or Odd
num = 15

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# Exercise 3: Largest of Three Numbers
a, b, c = 10, 25, 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication Table
n = 5

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# Exercise 5: Factorial
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)
