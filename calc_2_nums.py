def calculator():
    while True:
        try:
            num1 = int(input("Insert first number:  "))
            break
        except ValueError:
            print("Invalid input. Try again")

    while True:
        try:
            num2 = int(input("Insert second number:  "))
            break
        except ValueError:
            print("Invalid input. Try again")
 

    while True:
        opr = input("Choose operation(+, -, *, or /):  ")
        result = None

        if opr not in ['+', '-', '*', '/']:
            print('Invalid operation. Try again')
            continue
        elif opr == '+':
            result = num1 + num2
        elif opr == '-':
            result = num1 - num2
        elif opr == '*':
            result = num1 * num2
        elif opr == '/':
            if num2 == 0:
                print("You can't divide by zero.")
                continue
            result = num1 / num2

        if result is not None:
            print(result)
        return result


calculator()