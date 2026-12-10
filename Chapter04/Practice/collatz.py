def collatz(number):
    try:
        while number!=1:
            if(number % 2 == 0):
                number = number/2
                print(str(number))
            else:
                number = 3*number+1
                print(str(number))
        return(number)
    except:
        print(end='')
    
def input_number():
    try:
        number = int(input('Enter Number: '))
        return number
    except ValueError:
        print('Input a Number')
         
collatz(input_number())
