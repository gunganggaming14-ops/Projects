print("***"*10)
print("Welcome to my calculator")
print("***"*10)

operators = ["+", "-", "*", "/"]

while True:
    option = input("Choose an option +, -, /, *: ")
    if option in operators:
        break
    else:
        print("Invalid input!")
        

if option == operators[0]:
    num1 = float(input("Enter number 1: "))
    num2 = float(input("Enter number 2: "))
    numadd = num1 + num2
    print(f"The added number is {numadd}!")

if option == operators[1]:
    num3 = float(input("Enter number 1: "))
    num4 = float(input("Enter number 2: "))
    numneg = num3 - num4
    print(f"The subtracted number is {numneg}!")

if option == operators[2]:
    num5 = float(input("Enter number 1: "))
    num6 = float(input("Enter number 2: "))
    nummulti = num5 * num6
    print(f"The multiplied number is {nummulti}!")


while True:
    if option == operators[3]:
        num7 = float(input("Enter number 1: "))
        num8 = float(input("Enter number 2: "))
    if num7 == 0 or num8 == 0:
        print("Number can't be divisble by zero!")
        continue
    else:
        numdiv = num7 / num8
        print(f"The divided number is %.2f!" %numdiv)