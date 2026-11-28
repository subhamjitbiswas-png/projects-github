def calculator() :
    print("--- Basic Calculator---")
    num1 = float(input("Enter the first number : "))
    OP   = input("Enter operator (+ , - , *, /) : ")
    num2 = float(input("Enter the second number : "))
    if OP == "+" :
        print(f"result: {num1 + num2}")
    elif OP == "-" :
        print(f"result: {num1 - num2}")
    elif OP == "*" :
        print(f"result {num1 * num2} ")
    elif OP == "/" :
        print(f"result {num1 / num2} " if num2 != 0 else "Error : cannot divide by zero ")
    else :
        print("Invalid operator")

if __name__ == "__main__" :
        calculator()