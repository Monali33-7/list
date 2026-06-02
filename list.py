Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list{}
[]
[]
a = [3,3.5,"hi",8+7j,True,False]
type(a)
<class 'list'>
a = 7
type(a)
<class 'int'>
#append (to add in end )
a = ["luffy","zoro"]
a.append("sanji")
a
['luffy', 'zoro', 'sanji']
a.append(["chopper","sami"])
a
['luffy', 'zoro', 'sanji', ['chopper', 'sami']]
#extend to add more than one
a.extend("robin","brook")
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a.extend("robin","brook")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["robin","brook"])
a
['luffy', 'zoro', 'sanji', ['chopper', 'sami'], 'robin', 'brook']
#insert insert in index value
a.insert(3,"usop")
a
['luffy', 'zoro', 'sanji', 'usop', ['chopper', 'sami'], 'robin', 'brook']
#index
a.index("sami")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.index("sami")
ValueError: list.index(x): x not in list
a.index("sanji")
2
#copy()
b = a.copy()
b
['luffy', 'zoro', 'sanji', 'usop', ['chopper', 'sami'], 'robin', 'brook']
a
['luffy', 'zoro', 'sanji', 'usop', ['chopper', 'sami'], 'robin', 'brook']
>>> #sort alha order
>>> a.sort()
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a.sort()
TypeError: '<' not supported between instances of 'list' and 'str'
>>> a = ["naruto","sasuke","sakura"]
>>> a.sort()
>>> a
['naruto', 'sakura', 'sasuke']
>>> b = 24,5,3,4,5,6,7,78,9,9,0,8,7,65,4
>>> b = [24,5,3,4,5,6,7,78,9,9,0,8,7,65,4]
>>> b.sort()
>>> b
[0, 3, 4, 4, 5, 5, 6, 7, 7, 8, 9, 9, 24, 65, 78]
>>> #reverse
>>> a.reverse()
>>> a
['sasuke', 'sakura', 'naruto']
>>> a.pop(1)
'sakura'
>>> a
['sasuke', 'naruto']
>>> a.pop()
'naruto'
>>> a
['sasuke']
>>> #input only empty or index value
>>> a.remove("sasuke")
>>> a
[]
>>> a = ["one peice","naruto","bleach"]
>>> len(a)
3
>>> a.count("naruto")
1
>>> #clear
>>> a.clear()
>>> a
[]
>>> a.append("tajiro")
>>> a
['tajiro']
