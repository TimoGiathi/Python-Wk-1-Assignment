first_num_str=input("Enter your first number: ")
first_num=int(first_num_str)
second_num_str=input("What is your second number: ")
second_num=int(second_num_str)
operand=input("Enter your operand: ")

def calculate_program():
    if operand=='+':
        result=first_num + second_num
    elif operand=='-':
        result=first_num - second_num
    elif operand=='/':
        result=first_num/second_num
    elif operand=='*':
        result=first_num*second_num
    elif operand=='%':
        result=first_num%second_num
    elif operand=='**':
        result=first_num**second_num
    elif operand=='//':
        result=first_num//second_num
    else:
        print("Please choose a valid operand - +,-,/,*,%")
        return
    print(f"{first_num} {operand} {second_num} is {result}")

calculate_program()


