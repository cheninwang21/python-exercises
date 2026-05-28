def both_odd(a, b):
    if a % 2 == 1 and b % 2 == 1:
        return True
    else:
        return False
both_odd(2,7)
def factorial(n):
    k=1
    for i in range(1,n+1):
        k=i*k
    return k
def is_triangle(a, b, c):
    if a < 0 or b < 0 or c < 0:
        return False
    if a+b>c and a+c>b and b+c>a:
        return True
    else:
        return False
def number_of_six(n):
    k=0
    while n>0:
        if n%10==6:
            k=k+1
        n=n//10
    return k
def max_digit(x):
    k=0
    while x>0:
        if x%10>k:
            k=x%10
        x=x//10
    return k
        
    