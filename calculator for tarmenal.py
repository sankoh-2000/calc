def calculator(self, num1, num2):
     self.num1 = num1
     self.num2 = num2
     return calculator(self,num1,num2)
while True:
    print("press 1 to add")
    print("press 2 to sub")
    print("press 3 to multiply")
    print("press 4 to Quite")
    option = input()

    if option == "1":
        num1 = int(input("enter num1"))
        num2 = int(input("enter num2"))
        add = num1 + num2
        print(add)
    elif option == "2":
        num1 = int(input("enter num1"))
        num2 = int(input("enter num2"))
        sub = num1 - num2
        print(sub)
    elif  option == "3":
        num1 = int(input("enter num1"))
        num2 = int(input("enter num2"))
        multiply = num1 * num2
        print(multiply)

    else:
        if option == "4":
            print("Good bye")
        else:
            break
