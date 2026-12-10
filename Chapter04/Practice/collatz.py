def collatz(number):
    while number != 1:
        if number % 2 == 0:
            number = number // 2
            print(str(number))
        else:
            number = 3 * number + 1
            print(number)
    return number


def input_number():
    while True:
        try:
            number = abs(int(input("Enter Number: ")))
            if number == 0:
                continue
            break
        except ValueError:
            print("Input a Number")
    return number

collatz(input_number())