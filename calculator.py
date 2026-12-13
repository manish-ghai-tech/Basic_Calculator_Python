# Welcome to Manish Codes

OPERATIONS = ('*','/','-','+')

# +
def add(a, b):
    answer = a + b
    return answer
# -
def subtract(a, b):
    answer = a - b
    return answer
# *
def multiply(a, b):
    answer = a * b
    return answer
# /
def divide(a, b):
    if b == 0:
        return 'ERROR | can not divide by zero'
    else:
        answer = a / b
        return answer

def get_user_input():
    while True:
        first_number = input('Put in the first number ')
        try:
            first_number = float(first_number)
            break
        except ValueError:
            print('ERROR | input a number')
            continue

    while True:
        second_number = input('Put in the second number ')
        try:
            second_number = float(second_number)
            break
        except ValueError:
            print('ERROR | input a number')
            continue

    user_operation = input('What operation do you want to use? (+, -, *, /)')
    if user_operation not in OPERATIONS:
        print(f'{user_operation} is not an operation')
        user_operation = input('What operation do you want to use? (+, -, *, /)')

    return  first_number, second_number,  user_operation


def calculate(first_number, second_number, user_operation):
    if user_operation == '*':
        answer = multiply(float(first_number), float(second_number))
        return answer

    if user_operation == '+':
        answer = add(float(first_number), float(second_number))
        return answer

    if user_operation == '-':
        answer = subtract(float(first_number), float(second_number))
        return answer

    if user_operation == '/':
        answer = divide(float(first_number), float(second_number))
        return answer

first_number, second_number, user_operation = get_user_input()
print(calculate(first_number, second_number, user_operation))


while True:
    calculate_again = input('Would you like to calculate again? (y/n)')

    if calculate_again.lower() == 'y':
        first_number, second_number, user_operation = get_user_input()
        print(calculate(first_number, second_number, user_operation))
    elif  calculate_again.lower() == 'n':
        print('bye')
        break
    else:
        print('Please put y for yes and n for no')
        continue