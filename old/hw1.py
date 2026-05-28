from operator import add, sub
import inspect, ast
import inspect, re

def a_sub_abs_b(a,b):
    if b >=0:
        h=sub
    else:
        h=add
    return h(a, b)

def two_of_three(x,y,z):\
    """Return a*a + b*b, where a and b are the two largest members of the
    positive numbers x, y, and z.

    >>> two_of_three(1, 2, 3)
    13
    >>> two_of_three(5, 3, 1)
    34
    >>> two_of_three(10, 2, 8)
    164
    >>> two_of_three(5, 5, 5)
    50
    >>> # check that your code consists of nothing but an expression (this docstring)
    >>> # and a return statement
    >>> import inspect, ast
    >>> [type(x).__name__ for x in ast.parse(inspect.getsource(two_of_three)).body[0].body]
    ['Expr', 'Return']
    """
    return x**2+y**2+z**2-(min(x,y,z)**2)
#print(two_of_three(5,5,5))

def largest_factor(x):
    for i in range(2,x):
        if x%i==0:#不是素数 
            return round(x/i)
    return 1

def if_function(condition,true_result,false_result):
    if condition:
        return true_result
    else:
        return false_result

def with_if_statement():#c返回false t永远不会被调用
    if c():
        return t()
    else:
        return f()

def with_if_function():#调用 即使c返回false，t也会被调用
    return if_function(c(), t(), f())

def c():
    return False
def t():
    print(1)
def f():
    print(2)
    #return None

def hailstone(x):
    print(x)
    k=1
    while x!=1:
        if x%2==0:#偶数
            x=x/2
            print(int(x))
            k=k+1
        else:
            x=3*x+1
            print(int(x))
            k=k+1
    return k

def falling(n,k):
    s=1
    if k==0:
        return 1
    else:
        for i in range(0,k):
            s=s*n
            n=n-1
        return s

def double_ones(n):
    string=str(n)#整数转化为字符串
    #print(len(str(n)))
    if len(str(n))==1:
        return False
    for i in range(len(str(n))):
        #print(string[i])
        if string[i] =='1' and string[i+1]=='1':
            return True
    return False





