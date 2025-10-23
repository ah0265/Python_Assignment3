def cal_factorial(a):
    fact = 1
    for i in range(1,a+1):
        fact = fact*i
    return fact
    
a = int(input("Enter a number: "))
print(f"Factorial of {a} is: {cal_factorial(a)}")
