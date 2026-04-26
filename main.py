def ifSame(number1, number2):
    if((number1 ^ number2) != 0):
        print("Numbers are not the same.")
    else:
        print("Numbers are the same.")

number1 = int(input("Enter number 1 : "))
number2 = int(input("Enter number 2 : "))
ifSame(number1 , number2)