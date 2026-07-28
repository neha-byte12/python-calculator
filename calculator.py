def addition(n1,n2):
        return n1 + n2
def subtraction(n1,n2):
        return n1 - n2
def multiply(n1,n2):
        return n1 * n2
def division(n1,n2):
        return n1 // n2       
valid_operations = ("+","-","*","/","=")
num = int(input("Enter a number: "))
while True:
        
        while True:
                operation = input("Enter your operation: ")
                if operation in valid_operations:
                        break
                else:
                        print("Please enter valid input")
        if operation == "=":
                print(f"Result: {num}")
                print("Exit")
                break

        num2 = int(input("Enter a number: "))
        if operation == "+":
                result = addition(num,num2)
        if operation == "-":
                result = subtraction(num,num2)
        if operation == "*":
                result = multiply(num,num2)
        if operation == "/":
                while num2 == 0:
                        print("Divison by 0 is not possible")
                        num2 = int(input("Enter second number: "))
                result = division(num,num2)
        num = result