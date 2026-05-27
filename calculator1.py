def add (p, q):
    return p + q

def subtract (p, q):
    return p - q

def multiply (p, q):
    return p * q

def divide (p, q):
    return p / q

print("Please select you operation:")
print("a. Addition")
print("b. Subtraction")
print("c. Multiplication")
print("d. Division")

choice = input ("Please enter chosen operation (a/b/c/d):")

num_1 = int(input("Please enter your first number:"))
num_2 = int(input("Please enter your second number:"))

if choice == 'a':
    print (num_1,"+",num_2, "=", add (num_1, num_2))

elif choice == 'b':
    print(num_1, "-",num_2, "=", subtract (num_1, num_2))

elif choice == 'c':
    print(num_1, "*", num_2, "=", multiply (num_1, num_2))

elif choice == 'd':
    print(num_1,"/", num_2, "=", divide (num_1, num_2))

else:
    print("This is an invlaid input...")