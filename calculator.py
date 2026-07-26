def addition(n1,n2):
        return n1 + n2
def subtraction(n1,n2):
        return n1 - n2
def multiply(n1,n2):
        return n1 * n2
def division(n1,n2):
        return n1 // n2       
while True:
                
        print("===== Calculator =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")
        while True:
                if choice.isdigit():
                        choice = int(choice)
                        if choice > 5 or choice < 1:
                                print("Choose number from 1 to 5")
                                choice = input("Enter your choice (1-5): ")
                        else:
                                break
                else:
                        print("Please Enter a valid input")
                        choice = input("Enter your chocie (1-5): ")
        if choice == 5:
                print("Exit")
                break
        print(f"You selected option {choice}")
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))


        if choice == 1:
                print(addition(num1,num2))
        if choice == 2:
                print(subtraction(num1,num2))
        if choice == 3:
                print(multiply(num1,num2))
        if choice == 4:
                while num2 == 0:
                        print("Divison by 0 is not possible")
                        num2 = int(input("Enter second number: "))
                print(division(num1,num2))