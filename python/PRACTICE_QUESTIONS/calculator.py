class Calculator:
    def cal(self):
        print("\n*****Calculator*****")
        print("1. Addition")
        print("2. Subraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulas")
        print("6. Clear")
        print("7. Exit")
                
        choice=int(input("Enter your choice: "))
        if choice<=5:
            num1 =int(input("Enter 1st number: "))
            num2 =int(input("Enter 2nd number: "))
        elif choice==6 or choice==7:
            print("print success")
        else:
            print("Invalid choice")
        
        match choice:
            case 1:
                print("Addition:",num1+num2)
            case 2:
                print("Subraction:",num1-num2)
            case 3:
                print("Multiplication:",num1*num2)
            case 4:
                print("Division:",num1/num2)
            case 5:
                print("Modulas:",num1%num2)
            case 6:
                print("Cleared successfully")
            case 7:
                print("Calculation end")
            case _:
                print("Invalid Calculation")
c=Calculator()
c.cal()


