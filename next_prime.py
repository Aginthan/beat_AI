def checkprime(x):
    
    if x <= 1:
        return False
    if x == 2 or x == 3:
        return True
    
    else:
        r = int(x ** 0.5)
        for i in range(2, r + 1):
            if x%i == 0:
                return False
        return True

def nextPrime(n):
    
    if n <= 1:
        return 2
    else:
        if n%2 == 0:
            x = n + 1
            while not checkprime(x):
                x += 2
            return x
        else:
            x = n + 2
            while not checkprime(x):
                x += 2
            return x

print(" Are you a male or female: ")
gender = input()
if gender == "male" :
    print(" Enter your value Mr. : ")
else:
    print("Enter your value Ms. : ")



n = int(input())
print(f"The Next Prime Number is: {nextPrime(n)}")