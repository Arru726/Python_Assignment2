n = int(input("Enter how many numbers you want?"))

for i in range(n):
    num = int(input("Enter a number: "))
    
    #Checking if it is positive or not
    if num > 0:
        print(num, "is positive")
    elif num < 0:
        print(num, "is negative")
    else:
        print(num, "is zero")
    
    #Checking if odd or even
    
    if num%2 == 0:
        print(num, "is even")
    else:
        print(num, "is odd")
