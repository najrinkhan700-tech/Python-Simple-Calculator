# function to add two num
def sum_two_num(a,b):
    print("Addition =", a+b)

# function of product of two number
def product(a,b):
    print("Multiplication =", a*b)

# function of subtraction
def sub(a,b):
    print("Subtraction =", a-b)

# function to divide two num
def div(a,b):
    print("Division =", a/b)

# function to return power
def power(a,b):
    print("Power =", a**b)

# function to find the remainder
def rem(a,b):
    print("Remainder =", a%b)


print("The operations...")
print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Remainder\n6.Power")

choice = int(input("Enter your choice: "))
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

match choice:
    case 1:
        sum_two_num(a, b)
    case 2:
        sub(a, b)
    case 3:
        product(a, b)
    case 4:
        div(a, b)
    case 5:
        rem(a, b)
    case 6:
        power(a, b)
    case _:
        print("Invalid choice!")
