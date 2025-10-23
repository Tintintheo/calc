def add(a, b):
    i = (a+b)
    return (i)

def sub(a, b):
    i = (a-b)
    return (i)
    
def multi(a, b):
    i = (a * b)
    return (i)
    
def divi (a, b):
    i = (a / b)
    return (i)
    
def test (user_input):
    if not user_input.strip():
        print("You must enter something!")
        return False
    
    try: 
        choice = int(user_input) 
        return choice
     
    except ValueError:
        print("Please enter a valid number (not a letter).")
        return False
        
print("Pick one choice ")
print("1 : Addition ")
print("2 : Subtraction ")
print("3 : Multiplication ")
print("4 : Division ")

while True:
    choice = test(input('Enter the number of your choice '))
    
    if (choice is False):
        continue 
    if choice in [1, 2, 3, 4]:
        option = choice
        break
    else:
        print ('Enter 1, 2, 3 or 4 ')

while True:
    choice = test(input('Enter first number '))
    if (choice is False):
        continue
    a = choice
    break

while True:
    choice = test(input('Enter second number '))
    if (choice is False):
        continue 
    if option == 4 and choice == 0:
        print("Cannot divide by zero! Please enter a different number.") 
        continue 
    b = choice
    break

if (option == 1):
    print ("This equals ", add(a, b))
elif (option == 2):
    print ("This equals ", sub(a, b))
elif (option == 3):
    print ("This equals ", multi(a, b))
elif (option == 4):
    print ("This equals ", divi(a, b))