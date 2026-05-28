""" Homework 4: Data Abstraction and Trees"""

from ADT import make_city, get_name, get_lat, get_lon, tree, label, branches, is_leaf, print_tree

#####################
# Required Problems #
#####################

def couple(lst1, lst2):
    """Return a list that contains lists with i-th elements of two sequences
    coupled together.
    >>> lst1 = [1, 2, 3]
    >>> lst2 = [4, 5, 6]
    >>> couple(lst1, lst2)
    [[1, 4], [2, 5], [3, 6]]
    >>> lst3 = ['c', 6]
    >>> lst4 = ['s', '1']
    >>> couple(lst3, lst4)
    [['c', 's'], [6, '1']]
    """
    assert len(lst1) == len(lst2)
    "*** YOUR CODE HERE ***"
    result=[]
    for i in range(len(lst1)):
        a=[]
        a.append(lst1[i])
        a.append(lst2[i])
        result.append(a)
    return result




from math import sqrt
def distance(city1, city2):
    """
    >>> city1 = make_city('city1', 0, 1)
    >>> city2 = make_city('city2', 0, 2)
    >>> distance(city1, city2)
    1.0
    >>> city3 = make_city('city3', 6.5, 12)
    >>> city4 = make_city('city4', 2.5, 15)
    >>> distance(city3, city4)
    5.0
    """
    "*** YOUR CODE HERE ***"
    a=get_lat(city1)-get_lat(city2)
    b=get_lon(city1)-get_lon(city2)
    return sqrt(a*a+b*b)

def closer_city(lat, lon, city1, city2):
    """
    Returns the name of either city1 or city2, whichever is closest to
    coordinate (lat, lon).

    >>> berkeley = make_city('Berkeley', 37.87, 112.26)
    >>> stanford = make_city('Stanford', 34.05, 118.25)
    >>> closer_city(38.33, 121.44, berkeley, stanford)
    'Stanford'
    >>> bucharest = make_city('Bucharest', 44.43, 26.10)
    >>> vienna = make_city('Vienna', 48.20, 16.37)
    >>> closer_city(41.29, 174.78, bucharest, vienna)
    'Bucharest'
    """
    "*** YOUR CODE HERE ***"
    c = make_city('c', lat, lon)
    d1 = distance(c, city1)
    d2 = distance(c, city2)
    if d1 < d2:
        return get_name(city1)
    else:
        return get_name(city2)

def nut_finder(t):
    """Returns True if t contains a node with the value 'nut' and
    False otherwise.

    >>> scrat = tree('nut')
    >>> nut_finder(scrat)
    True
    >>> sproul = tree('roots', [tree('branch1', [tree('leaf'), tree('nut')]), tree('branch2')])
    >>> nut_finder(sproul)
    True
    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> nut_finder(numbers)
    False
    >>> t = tree(1, [tree('nut',[tree('not nut')])])
    >>> nut_finder(t)
    True
    """
    "*** YOUR CODE HERE ***"
    if label(t)=='nut':
        return True
    else:
        for b in branches(t):
            if nut_finder(b):
                return True
    return False

def sprout_leaves(t, values):
    """Sprout new leaves containing the data in values at each leaf in
    the original tree t and return the resulting tree.

    >>> t1 = tree(1, [tree(2), tree(3)])
    >>> print_tree(t1)
    1
      2
      3
    >>> new1 = sprout_leaves(t1, [4, 5])
    >>> print_tree(new1)
    1
      2
        4
        5
      3
        4
        5

    >>> t2 = tree(1, [tree(2, [tree(3)])])
    >>> print_tree(t2)
    1
      2
        3
    >>> new2 = sprout_leaves(t2, [6, 1, 2])
    >>> print_tree(new2)
    1
      2
        3
          6
          1
          2
    """
    "*** YOUR CODE HERE ***"
    #叶节点（Leaf node）是树数据结构中的末端节点，也称为叶子节点。在树中，叶节点是没有子节点的节点，它们是树的最底层节点。
    #具体来说，叶节点是指没有分支或子节点的节点。它们是树的终端节点，不再延伸或分支出其他节点。


    if is_leaf(t):
        return tree(label(t),[tree(i) for i in values])
    else:
        return tree(label(t),[sprout_leaves(b,values) for b in branches(t)])
    #列表推导式：[expression for item in iterable]
    #其中，expression 是要应用于每个迭代项的表达式，item 是迭代器中的每个元素，iterable 是一个可迭代对象，如列表、元组、字符串等。



def add_trees(t1, t2):
    """
    >>> numbers = tree(1,
    ...                [tree(2,
    ...                      [tree(3),
    ...                       tree(4)]),
    ...                 tree(5,
    ...                      [tree(6,
    ...                            [tree(7)]),
    ...                       tree(8)])])
    >>> print_tree(add_trees(numbers, numbers))
    2
      4
        6
        8
      10
        12
          14
        16
    >>> print_tree(add_trees(tree(2), tree(3, [tree(4), tree(5)])))
    5
      4
      5
    >>> print_tree(add_trees(tree(2, [tree(3)]), tree(2, [tree(3), tree(4)])))
    4
      6
      4
    >>> print_tree(add_trees(tree(2, [tree(3, [tree(4), tree(5)])]), \
    tree(2, [tree(3, [tree(4)]), tree(5)])))
    4
      6
        8
        5
      5
    """
    "*** YOUR CODE HERE ***"
    if  t1== None:
        return t2
    if  t2== None:
        return t1
    new_label = label(t1) + label(t2)
    new_branches = []
    len1 = len(branches(t1))
    len2 = len(branches(t2))
    if len1 < len2:
        for i in range(len1):
            b1 = branches(t1)[i]
            b2 = branches(t2)[i]
            new_branch = add_trees(b1,b2)
            new_branches.append(new_branch)
        remian_branch = branches(t2)[len1:]
        new_branches.extend(remian_branch)
        #extend() 用于将另一个可迭代对象中的元素逐个添加到列表的末尾，扩展列表的长度；而 append() 用于将一个元素添加到列表的末尾。
        #extend() 接受一个可迭代对象作为参数，可以是列表、元组、字符串等；而 append() 接受一个单个的元素作为参数。
        #extend() 将可迭代对象中的元素逐个添加到列表中，而 append() 将元素作为一个整体添加到列表中。

    else:
        for i in range(len2):
            b1 = branches(t1)[i]
            b2 = branches(t2)[i]
            new_branch = add_trees(b1,b2)
            new_branches.append(new_branch)
        remian_branch = branches(t1)[len2:]
        new_branches.extend(remian_branch)
    
    return tree(new_label, new_branches)



def bigpath(t, n):
    """Return the number of paths in t that have a sum larger or equal to n.

    >>> t = tree(1, [tree(2), tree(3, [tree(4), tree(5)])])
    >>> bigpath(t, 3)
    4
    >>> bigpath(t, 6)
    2
    >>> bigpath(t, 9)
    1
    """
    "*** YOUR CODE HERE ***"
    if t is None:
        return 0
    else:
        root_value = label(t)
        count = 0

        if root_value >= n:
            count += 1

        for branch in branches(t):
            count += bigpath(branch, n - root_value)

        return count


def bigger_path(t, n):
    """Return the number of paths in t that have a sum larger or equal to n.

    >>> t = tree(1, [tree(2), tree(3, [tree(4), tree(5)])])
    >>> bigger_path(t, 3)
    9
    >>> bigger_path(t, 6)
    4
    >>> bigger_path(t, 9)
    1
    """
    "*** YOUR CODE HERE ***"
    if is_leaf(t):
        return bigpath(t,n)
    else:
        cnt=bigpath(t,n)
        for b in branches(t):
            cnt+=bigger_path(b,n)
        return cnt


##########################
# Just for fun Questions #
##########################

def fold_tree(t, base_func, merge_func):
    """Fold tree into a value according to base_func and merge_func"""
    "*** YOUR CODE HERE ***"
    if is_leaf(t):
        return base_func(t)
    else:
        base = base_func(t)
        branch = [fold_tree(b, base_func, merge_func) for b in branches(t)]
        return merge_func(base, branch)
def count_leaves(t):
    """Count the leaves of a tree.

    >>> t = tree(1, [tree(2), tree(3, [tree(4), tree(5)])])
    >>> count_leaves(t)
    3
    """
    return fold_tree(t, lambda x:1, lambda x,y: sum(y))

def label_sum(t):
    """Sum up the labels of all nodes in a tree.

    >>> t = tree(1, [tree(2), tree(3, [tree(4), tree(5)])])
    >>> label_sum(t)
    15
    """
    return fold_tree(t, label, lambda x, y:x + sum(y))

def preorder(t):
    """Return a list of the entries in this tree in the order that they
    would be visited by a preorder traversal.

    >>> t = tree(1, [tree(2), tree(3, [tree(4), tree(5)])])
    >>> preorder(t)
    [1, 2, 3, 4, 5]
    """
    return fold_tree(t, lambda x: [label(x)], lambda x,y: x + [lst[i] for lst in y for i in range(len(lst))])