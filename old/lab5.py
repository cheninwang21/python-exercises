def count(t, n, x):
    """Return the number of times that x appears in the first n elements of iterator t.

    >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> count(s, 10, 9)
    3
    >>> s2 = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> count(s2, 3, 10)
    2
    >>> s = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
    >>> count(s, 1, 3)
    1
    >>> count(s, 4, 2)
    3
    >>> next(s)
    2
    >>> s2 = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
    >>> count(s2, 6, 6)
    2
    """
    "*** YOUR CODE HERE ***"
    k = 0
    for i in range(n):
        item = next(t)
        if item == x:
            k += 1
    return k
#s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#print(count(s, 10, 9))


def repeated(t, k):
    """Return the first value in iterator T that appears K times in a row.
    Iterate through the items such that if the same iterator is passed into
    the function twice, it continues in the second call at the point it left
    off in the first.

    >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(s, 1)
    10
    >>> repeated(s, 2)
    9
    >>> s2 = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
    >>> repeated(s2, 3)
    8
    >>> s = iter([3, 2, 2, 2, 2, 2, 2, 4, 4, 5, 5, 5])
    >>> repeated(s, 3)
    2
    >>> repeated(s, 3)
    2
    >>> repeated(s, 3)
    5
    >>> s2 = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
    >>> repeated(s2, 3)
    2
    """
    assert k >= 1
    "*** YOUR CODE HERE ***"
    count = 0
    pre_i = None
    for i in t:
        if i == pre_i:
            count += 1
        else:
            count = 1   #k==1的情况
        
        if count == k:
            return i
        
        pre_i = i
    return None
#s2 = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#print(repeated(s2, 3))



#在生成器函数中，yield语句用于产生一个值并暂停函数的执行。
#当生成器被迭代时，每次遇到yield语句时，函数将生成一个值并将其返回给调用者，然后函数的状态被暂停并保存。
#当下次迭代生成器时，函数会从上次暂停的位置继续执行，并继续执行到下一个yield语句，产生下一个值。
#这种暂停和恢复执行的过程会一直持续，直到函数执行完毕或遇到了return语句。
#可以将生成器函数看作是一个带有暂停和恢复执行功能的函数。
#每次调用生成器函数时，它都会返回一个生成器对象，而不是立即执行函数体内的代码。
#生成器对象可以用于迭代，并在每次迭代时产生一个值。
def scale(it, multiplier):
    """Yield elements of the iterable it scaled by a number multiplier.

    >>> m = scale(iter([1, 5, 2]), 5)
    >>> type(m)
    <class 'generator'>
    >>> list(m)
    [5, 25, 10]
    >>> # generators allow us to represent infinite sequences!!!
    >>> def naturals():
    ...     i = 0
    ...     while True:
    ...         yield i
    ...         i += 1
    >>> m = scale(naturals(), 2)
    >>> [next(m) for _ in range(5)]
    [0, 2, 4, 6, 8]
    """
    "*** YOUR CODE HERE ***"
    for i in it:
        yield i * multiplier
#m = scale(iter([1, 5, 2]), 5)
#print(type(m))
#print(list(m))
    

#while True:
#while True语句在Python中创建了一个无限循环。它允许循环内的代码无限重复，直到满足特定条件或显式中断循环为止。
def merge(a, b):
    """Merge two generators that are in increasing order and without duplicates.
    Return a generator that has all elements of both generators in increasing
    order and without duplicates.

    >>> def sequence(start, step):
    ...     while True:
    ...         yield start
    ...         start += step
    >>> a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
    >>> b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
    >>> result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
    >>> [next(result) for _ in range(10)]
    [2, 3, 5, 7, 8, 9, 11, 13, 14, 15]
    """
    "*** YOUR CODE HERE ***"
    m = next(a)
    n = next(b)
    while True:
        if m < n:
            yield m
            m = next(a)
        elif n < m:
            yield n
            n = next(b)
        else:
            yield m
            m = next(a)
            n = next(b)
'''def sequence(start, step):
        while True:
            yield start
            start += step
a = sequence(2, 3) # 2, 5, 8, 11, 14, ...
b = sequence(3, 2) # 3, 5, 7, 9, 11, 13, 15, ...
result = merge(a, b) # 2, 3, 5, 7, 8, 9, 11, 13, 14, 15
print([next(result) for _ in range(10)])
'''
    


def hailstone(n):
    """Return a generator that outputs the hailstone sequence.

    >>> for num in hailstone(10):
    ...     print(num)
    10
    5
    16
    8
    4
    2
    1
    """
    "*** YOUR CODE HERE ***"
    while n != 1:
        yield n
        if n%2 == 0:    #偶数
            n = n // 2
        else:
            n = 3 * n + 1
    yield 1
#for num in hailstone(10):
#    print(num)