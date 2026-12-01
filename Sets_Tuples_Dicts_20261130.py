# Sets_Tuples_Dicts_20261130
#
#
'''
>>> a = ()
>>> type(a)
<class 'tuple'>
>>> b = (1)
>>> type(b)
<class 'int'>
>>> c = (1, )
>>> type(c)
<class 'tuple'>
>>> # If you’re creating a one-item tuple, you must include a trailing comma, like this: (1, )
>>> 
>>> 
>>> 
>>> student = ("Marcy", 8, "History", 3.5)
>>> student
('Marcy', 8, 'History', 3.5)
>>> student[0]
'Marcy'
>>> student[0] = "Bob"
Traceback (most recent call last):
  File "<python-input-16>", line 1, in <module>
    student[0] = "Bob"
    ~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
>>> name, age, subject, grade = student
>>> name
'Marcy'
>>> age
8
>>> subject
'History'
>>> grade
3.5
>>> 
>>> def http_status_code():
...     return 200, "OK"
...     
>>> code, value = http_status_code()
>>> code
200
>>> value
'OK'
>>> 

--SETS--
You can’t create an empty set with {}. That creates a dict. Create an empty set with set() instead.

While you’re learning Python, it’s useful to use type(), dir() and help() as often as possible.

sets can’t contain mutable types

#########################################################
You can consider a set to behave a lot like a dictionary that only contains keys (and no values). 
The way that sets allow you to quickly check if an item is contained in them or not is with an algorithm called a hash. 
I won’t cover the details, but an algorithm is a way of representing an immutable data type 
with a unique numerical representation. 
An immutable data type is one where the contents can’t be changed after creation.


#########################################################
Tip: If your set contains items of the same type, and you want to sort the items, 
you’ll need to convert the set to a list first.

Or, you can use the built-in sorted(sequence) method, which will do the conversion for you.


#########################################################
adding to and removing from sets
Since a set has no order, we can’t add or remove items to it by index.

Instead, the operations are called with items.

Add items to a set with my_set.add(item).

Be careful passing in a string to my_set.update(sequence). That’s because a string is a sequence of characters under the hood.


>>> # SETS
>>> my_new_set = {}
>>> type(my_new_set)
<class 'dict'>
>>> my_set = set()
>>> type(my_set)
<class 'set'>
>>> numbers = {3, 3, 2, 2, 1}
>>> numbers
{1, 2, 3}
>>> names = ['Nina','Max','Nina']
>>> names
['Nina', 'Max', 'Nina']
>>> set(names)
{'Nina', 'Max'}
>>> hash("Nina")
4826045835201214786
>>> hash([1, 2])
Traceback (most recent call last):
  File "<python-input-38>", line 1, in <module>
    hash([1, 2])
    ~~~~^^^^^^^^
TypeError: unhashable type: 'list'
>>> {"Nina"}
{'Nina'}
>>> {[]}
Traceback (most recent call last):
  File "<python-input-40>", line 1, in <module>
    {[]}
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
>>> my_set = {1, "a", 2, "b", "cat"}
>>> my_set
{'a', 1, 2, 'b', 'cat'}
>>> my_set
{'a', 1, 2, 'b', 'cat'}
>>> my_set = {"Red","Green","Blue"}
>>> my_set[0]
Traceback (most recent call last):
  File "<python-input-45>", line 1, in <module>
    my_set[0]
    ~~~~~~^^^
TypeError: 'set' object is not subscriptable
>>> my_set
{'Red', 'Green', 'Blue'}
>>> my_set[0]
Traceback (most recent call last):
  File "<python-input-47>", line 1, in <module>
    my_set[0]
    ~~~~~~^^^
TypeError: 'set' object is not subscriptable
>>> my_set[1]
Traceback (most recent call last):
  File "<python-input-48>", line 1, in <module>
    my_set[1]
    ~~~~~~^^^
TypeError: 'set' object is not subscriptable
>>> 
>>> 
>>> 
>>> 
>>> sorted(my_set)
['Blue', 'Green', 'Red']
>>> 
>>> 
>>> 
>>> colors = {"Red","Green","Blue"}
>>> colors.add("Orange")
>>> colors
{'Red', 'Green', 'Orange', 'Blue'}
>>> sorted(colors)
['Blue', 'Green', 'Orange', 'Red']
>>> colors
{'Red', 'Green', 'Orange', 'Blue'}
>>> colors.discard("Green")
>>> colors
{'Red', 'Orange', 'Blue'}
>>> 
>>> 
>>> 
>>> colors.remove('Blue')
>>> colors
{'Red', 'Orange'}
>>> colors = {'Red','Green'}
>>> numbers = {1, 3, 5}
>>> colors.update(numbers)
>>> coors
Traceback (most recent call last):
  File "<python-input-72>", line 1, in <module>
    coors
NameError: name 'coors' is not defined. Did you mean: 'colors'?
>>> colors
{'Red', 1, 3, 5, 'Green'}
>>> 
>>> 
>>> 
>>> 
>>> numbers = {1, 3, 5}
>>> numbers.update("Hello")
>>> numbers
{1, 3, 5, 'e', 'o', 'H', 'l'}
>>> # SET OPERATIONS
>>> 
>>> numbers = {1, 3, 5, 5}
>>> numbers
{1, 3, 5}
>>> rainbow_colors = {"Red","Orange","Yellow","Green","Blue","Violet"}
>>> favorite_colors = {"Blue","Pink","Black"}
>>> rainbow_colors | favorite_colors
{'Yellow', 'Red', 'Blue', 'Violet', 'Green', 'Pink', 'Orange', 'Black'}
>>> rainbow_colors & favorite_colors
{'Blue'}
>>> 


>>> help(set)
Help on class set in module builtins:                                                                                                                                          

class set(object)
 |  set(iterable=(), /)
 |
 |  Build an unordered collection of unique elements.
 |
 |  Methods defined here:
 |
 |  __and__(self, value, /)
 |      Return self&value.
 |
 |  __contains__(self, object, /)
 |      x.__contains__(y) <==> y in x.
 |
 |  __eq__(self, value, /)
 |      Return self==value.
 |
 |  __ge__(self, value, /)
 |      Return self>=value.
 |
 |  __gt__(self, value, /)                                                                                                                                                     
 |      Return self>value.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __iand__(self, value, /)                                                                                                                                                   
 |      Return self&=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __init__(self, /, *args, **kwargs)                                                                                                                                         
 |      Initialize self.  See help(type(self)) for accurate signature.                                                                                                         
 |                                                                                                                                                                             
 |  __ior__(self, value, /)                                                                                                                                                    
 |      Return self|=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __isub__(self, value, /)                                                                                                                                                   
 |      Return self-=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __iter__(self, /)                                                                                                                                                          
 |      Implement iter(self).                                                                                                                                                  
 |                                                                                                                                                                             
 |  __ixor__(self, value, /)                                                                                                                                                   
 |      Return self^=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __le__(self, value, /)                                                                                                                                                     
 |      Return self<=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __len__(self, /)                                                                                                                                                           
 |      Return len(self).                                                                                                                                                      
 |                                                                                                                                                                             
 |  __lt__(self, value, /)                                                                                                                                                     
 |      Return self<value.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __ne__(self, value, /)                                                                                                                                                     
 |      Return self!=value.                                                                                                                                                    
 |                                                                                                                                                                             
 |  __or__(self, value, /)                                                                                                                                                     
 |      Return self|value.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __rand__(self, value, /)                                                                                                                                                   
 |      Return value&self.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __reduce__(self, /)                                                                                                                                                        
 |      Return state information for pickling.                                                                                                                                 
 |                                                                                                                                                                             
 |  __repr__(self, /)                                                                                                                                                          
 |      Return repr(self).                                                                                                                                                     
 |                                                                                                                                                                             
 |  __ror__(self, value, /)                                                                                                                                                    
 |      Return value|self.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __rsub__(self, value, /)                                                                                                                                                   
 |      Return value-self.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __rxor__(self, value, /)                                                                                                                                                   
 |      Return value^self.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __sizeof__(self, /)                                                                                                                                                        
 |      S.__sizeof__() -> size of S in memory, in bytes.                                                                                                                       
 |                                                                                                                                                                             
 |  __sub__(self, value, /)                                                                                                                                                    
 |      Return self-value.                                                                                                                                                     
 |                                                                                                                                                                             
 |  __xor__(self, value, /)                                                                                                                                                    
 |      Return self^value.                                                                                                                                                     
 |                                                                                                                                                                             
 |  add(self, object, /)                                                                                                                                                       
 |      Add an element to a set.                                                                                                                                               
 |                                                                                                                                                                             
 |      This has no effect if the element is already present.                                                                                                                  
 |                                                                                                                                                                             
 |  clear(self, /)                                                                                                                                                             
 |      Remove all elements from this set.                                                                                                                                     
 |                                                                                                                                                                             
 |  copy(self, /)                                                                                                                                                              
 |      Return a shallow copy of a set.                                                                                                                                        
 |                                                                                                                                                                             
 |  difference(self, /, *others)                                                                                                                                               
 |      Return a new set with elements in the set that are not in the others.                                                                                                  
 |                                                                                                                                                                             
 |  difference_update(self, /, *others)                                                                                                                                        
 |      Update the set, removing elements found in others.                                                                                                                     
 |                                                                                                                                                                             
 |  discard(self, object, /)                                                                                                                                                   
 |      Remove an element from a set if it is a member.                                                                                                                        
 |                                                                                                                                                                             
 |      Unlike set.remove(), the discard() method does not raise                                                                                                               
 |      an exception when an element is missing from the set.                                                                                                                  
 |                                                                                                                                                                             
 |  intersection(self, /, *others)                                                                                                                                             
 |      Return a new set with elements common to the set and all others.                                                                                                       
 |                                                                                                                                                                             
 |  intersection_update(self, /, *others)                                                                                                                                      
 |      Update the set, keeping only elements found in it and all others.                                                                                                      
 |                                                                                                                                                                             
 |  isdisjoint(self, other, /)                                                                                                                                                 
 |      Return True if two sets have a null intersection.                                                                                                                      
 |                                                                                                                                                                             
 |  issubset(self, other, /)                                                                                                                                                   
 |      Report whether another set contains this set.                                                                                                                          
 |                                                                                                                                                                             
 |  issuperset(self, other, /)                                                                                                                                                 
 |      Report whether this set contains another set.                                                                                                                          
 |                                                                                                                                                                             
 |  pop(self, /)                                                                                                                                                               
 |      Remove and return an arbitrary set element.                                                                                                                            
 |                                                                                                                                                                             
 |      Raises KeyError if the set is empty.                                                                                                                                   
 |                                                                                                                                                                             
 |  remove(self, object, /)                                                                                                                                                    
 |      Remove an element from a set; it must be a member.                                                                                                                     
 |                                                                                                                                                                             
 |      If the element is not a member, raise a KeyError.                                                                                                                      
 |                                                                                                                                                                             
 |  symmetric_difference(self, other, /)                                                                                                                                       
 |      Return a new set with elements in either the set or other but not both.                                                                                                
 |                                                                                                                                                                             
 |  symmetric_difference_update(self, other, /)                                                                                                                                
 |      Update the set, keeping only elements found in either set, but not in both.                                                                                            
 |                                                                                                                                                                             
 |  union(self, /, *others)                                                                                                                                                    
 |      Return a new set with elements from the set and all others.                                                                                                            
 |                                                                                                                                                                             
 |  update(self, /, *others)                                                                                                                                                   
 |      Update the set, adding elements from all others.                                                                                                                       
 |                                                                                                                                                                             
 |  ----------------------------------------------------------------------                                                                                                     
 |  Class methods defined here:                                                                                                                                                
 |                                                                                                                                                                             
 |  __class_getitem__(object, /)                                                                                                                                               
 |      sets are generic over the type of their elements                                                                                                                       
 |                                                                                                                                                                             
 |  ----------------------------------------------------------------------                                                                                                     
 |  Static methods defined here:                                                                                                                                               
 |                                                                                                                                                                             
 |  __new__(*args, **kwargs)                                                                                                                                                   
 |      Create and return a new object.  See help(type) for accurate signature.                                                                                                
 |                                                                                                                                                                             
 |  ----------------------------------------------------------------------                                                                                                     
 |  Data and other attributes defined here:                                                                                                                                    
 |                                                                                                                                                                             
 |  __hash__ = None                                                                                                                                                            

>>> 
>>> 
>>> 
>>> 
>>> 
>>> 
>>> 
>>> 
>>> isub(rainbow_colors,'Red')
Traceback (most recent call last):
  File "<python-input-98>", line 1, in <module>
    isub(rainbow_colors,'Red')
    ^^^^
NameError: name 'isub' is not defined
>>> __isub__(rainbow_colors,'Red')
Traceback (most recent call last):
  File "<python-input-99>", line 1, in <module>
    __isub__(rainbow_colors,'Red')
    ^^^^^^^^
NameError: name '__isub__' is not defined
>>> 
>>> # https://www.geeksforgeeks.org/python/inplace-operators-python-set-1iadd-isub-iconcat/
>>> 
>>> 

# Dictionaries
>>> # Dictionaries
>>> 
>>> my_dic = {}
>>> my_dict = {}
>>> type(my_dict)
<class 'dict'>
>>> my_dict2 = dict()
>>> type(my_dict2)
<class 'dict'>
>>> 
>>> nums = {1: "one", 2: "two", 3: "three"}
>>> len(nums)
3
>>> nums
{1: 'one', 2: 'two', 3: 'three'}
>>> my_dict = {1: 1}
>>> my_dict = {1: []}
>>> my_dict
{1: []}
>>> my_dict3 = {[]: 1}
Traceback (most recent call last):
  File "<python-input-117>", line 1, in <module>
    my_dict3 = {[]: 1}
               ^^^^^^^
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
>>> nums = {"one": 1, "two": 2, "three": 3}
>>> nums
{'one': 1, 'two': 2, 'three': 3}
>>> nums["one"]
1
>>> nums["two"]
2
>>> nums["four"]
Traceback (most recent call last):
  File "<python-input-122>", line 1, in <module>
    nums["four"]
    ~~~~^^^^^^^^
KeyError: 'four'
>>> nums.get('four')
>>> 
>>> nums = {1: 'one', 2: 'two', 3: 'three'}
>>> nums.get(3)
'three'
>>> nums.get(4)
>>> type(result)
Traceback (most recent call last):
  File "<python-input-128>", line 1, in <module>
    type(result)
         ^^^^^^
NameError: name 'result' is not defined
>>> type(nums.get(3))
<class 'str'>
>>> type(nums.get(4))
<class 'NoneType'>
>>> 

# Adding and Removing Items
To add a new key value pair to the dictionary, you’ll use square-bracket notation.

If you try to put a key into a dictionary that’s already there, you’ll just end up replacing it.

Tip: To avoid subtle bugs, you can check if a particular key is in a dictionary with the in keyword. 
We’ll cover that technique in Chapter 6 - Control Statements and Looping.

# Adding and Removing Items
>>> 
>>> nums
{1: 'one', 2: 'two', 3: 'three'}
>>> nums[8] = 'eight'
>>> nums
{1: 'one', 2: 'two', 3: 'three', 8: 'eight'}
>>> 8 in nums
True
>>> nums[8] = 'ooops, overwritten'
>>> nums
{1: 'one', 2: 'two', 3: 'three', 8: 'ooops, overwritten'}
>>> colors = {"r": Red, "g": Green}
Traceback (most recent call last):
  File "<python-input-139>", line 1, in <module>
    colors = {"r": Red, "g": Green}
                   ^^^
NameError: name 'Red' is not defined
>>> colors = {"r": Red, "g": "Green"}
Traceback (most recent call last):
  File "<python-input-140>", line 1, in <module>
    colors = {"r": Red, "g": "Green"}
                   ^^^
NameError: name 'Red' is not defined
>>> colors = {"r": "Red", "g": "Green"}
>>> numbers = {1: "one", 2: "two"}
>>> colors.update(numbers)
>>> colors
{'r': 'Red', 'g': 'Green', 1: 'one', 2: 'two'}
>>> colors = {"Green": ["Spinach"]}
>>> colors
{'Green': ['Spinach']}
>>> colors["Green"].append("Apples")
>>> colors
{'Green': ['Spinach', 'Apples']}
>>> 

# Working with items, keys, and values

3. my_dict.items() gets all the items (key, value pairs) in a dictionary
Notice that my_dict.items() returns a type that looks like a list.

Note: this data structure looks like it contains two-item tuples containing the key, value pairs. 
Remember this, it’ll be important later on!

`************* python *********************
>>> nums = {1: 'one', 2: 'two', 3: 'three', 8: 'eight'} 
>>> nums.items() dict_items([(1, 'one'), (2, 'two'), (3, 'three'), (8, 'eight')])
`******************************************

>>> nums = {1: 'one', 2: 'two', 3: 'three', 8: 'eight'}
>>> nums.keys()
dict_keys([1, 2, 3, 8])
>>> nums.values()
dict_values(['one', 'two', 'three', 'eight'])
>>> nums.items()
dict_items([(1, 'one'), (2, 'two'), (3, 'three'), (8, 'eight')])
>>> nums
{1: 'one', 2: 'two', 3: 'three', 8: 'eight'}
>>> 

https://practical.learnpython.dev/03_sets_tuples_dicts/40_mutability/

# Practice

# Create an empty set
>>> my_set = {}
>>> type(my_set)
# Gotcha: using {} actually creates an empty dictionary. To create an empty set, use set()
>>> my_set = set()
>>> type(my_set)

# Let's create a non-empty set
>>> my_set = {1, 2, 3}
# We can add and remove items from the set
>>> my_set.add(4)
>>> my_set.remove(2)
# We can test if an item exists in the set
>>> 2 in my_set

# Unlike lists, every item in a set must be unique
>>> my_set
>>> my_set.add(3)
>>> my_set
# There is still only one 3 in the set
# my_set should equal {1, 3, 4}
>>> my_other_set = {1, 2, 3}
# We can combine two sets
>>> my_set.union(my_other_set)
# We can get the intersection of two sets
>>> my_set.intersection(my_other_set)


Tuples
Tuples are a lightweight way to hold information that describes something, like a person - their name, age, and hometown. 
You can think about it kind of like a row in a spreadsheet. Tuples are represented inside parentheses, 
however parentheses are not required to create a tuple, just a sequence of objects followed by commas.

>>> my_tuple = 1,
>>> my_tuple
# Let's add to our tuple
>>> my_tuple[1] = 2
Oops! Remember that tuples are immutable, so you can’t change them once they’ve been created. 
Tuples are great for moving data around in a lightweight way, 
because you can unpack them easily into multiple variables.

Dictionaries are great for storing data that you can index with keys. The keys must be unique, 
and the dictionaries are stored in the order you inserted items, however this is only guaranteed as of Python 3.7.


>> person = 'Jim', 29, 'Austin, TX'
>>> name, age, hometown = person
>>> name
'Jim'
>>> age
29
>>> hometown
'Austin, TX'
>>> my_dict[0]
Traceback (most recent call last):
  File "<python-input-186>", line 1, in <module>
    my_dict[0]
    ~~~~~~~^^^
KeyError: 0
>>> my_dict["hello"]
Traceback (most recent call last):
  File "<python-input-187>", line 1, in <module>
    my_dict["hello"]
    ~~~~~~~^^^^^^^^^
KeyError: 'hello'
>>> my_dict["hello"] = "world"
>>> my_dict
{1: [], 'hello': 'world'}
>>> my_dict["foo"] = "bar"
>>> my_dict
{1: [], 'hello': 'world', 'foo': 'bar'}
>>> my_dict["hello"]
'world'
>>> my_dict["baz"]
Traceback (most recent call last):
  File "<python-input-193>", line 1, in <module>
    my_dict["baz"]
    ~~~~~~~^^^^^^^
KeyError: 'baz'
>>> "baz" in my_dict
False
>>> my_dict.get("baz", "default response")
'default response'
>>> my_dict.keys()
dict_keys([1, 'hello', 'foo'])
>>> my_dict.Values()
Traceback (most recent call last):
  File "<python-input-197>", line 1, in <module>
    my_dict.Values()
    ^^^^^^^^^^^^^^
AttributeError: 'dict' object has no attribute 'Values'. Did you mean '.values' instead of '.Values'?
>>> my_dict.values()
dict_values([[], 'world', 'bar'])
>>> my_dict.items()
dict_items([(1, []), ('hello', 'world'), ('foo', 'bar')])
>>> 

# Mutability

# Lists are mutable
>>> my_list = [1, 2, 3]
>>> my_list[0] = 'a'
>>> my_list

# Dictionaries are also mutable
>>> my_dict = {"hello": "world"}
>>> my_dict["foo"] = "bar"
>>> my_dict

# Sets are mutable, but don't support indexing or item assignment, so you have to use add() and remove()
>>> my_set = {1, 2, 3}
>>> my_set[0] = 'a' # This will throw a TypeError
>>> my_set.add('a')
>>> my_set

# Tuples are immutable
>>> my_tuple = (1, 2, 3)
>>> my_tuple[0] = 'a' # This will throw a TypeError

945am
PS C:\dev\Python_Technical_Topics> 
PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/Activate.ps1
(.venv) PS C:\dev\Python_Technical_Topics> python                                                     
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> 
>>> my_list = [1, 2, 3]
>>> my_list[0] = a
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    my_list[0] = a
                 ^
NameError: name 'a' is not defined
>>> my_list[0] = 'a'
>>> my_list
['a', 2, 3]
>>> 
>>> my_dict = {'hello': 'world'}
>>> my_dict
{'hello': 'world'}
>>> my_dict2["foo"] = "bar"
Traceback (most recent call last):
  File "<python-input-8>", line 1, in <module>
    my_dict2["foo"] = "bar"
    ^^^^^^^^
NameError: name 'my_dict2' is not defined. Did you mean: 'my_dict'?
>>> my_dict["foo"] = "bar"
>>> my_dict
{'hello': 'world', 'foo': 'bar'}
>>> # SETS
>>> my_set = {1, 2, 3}
>>> my_set[0] = a
Traceback (most recent call last):
  File "<python-input-13>", line 1, in <module>
    my_set[0] = a
                ^
NameError: name 'a' is not defined
>>> my_set[0] = 'a'
Traceback (most recent call last):
  File "<python-input-14>", line 1, in <module>
    my_set[0] = 'a'
    ~~~~~~^^^
TypeError: 'set' object does not support item assignment
>>> my_set.add('a')
>>> my_set
{'a', 1, 2, 3}
>>> 
>>> # Tuples are immutable
>>> my_tuple = (1,2,3)
>>> my_tuple = 'a'
>>> my_tuple = (1,2,3)
>>> my_tuple[0] = 'a'
Traceback (most recent call last):
  File "<python-input-22>", line 1, in <module>
    my_tuple[0] = 'a'
    ~~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
>>> my_tuple[3] = 'a'
Traceback (most recent call last):
  File "<python-input-23>", line 1, in <module>
    my_tuple[3] = 'a'
    ~~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
>>> my_tuple[0] = 'a'
Traceback (most recent call last):
  File "<python-input-24>", line 1, in <module>
    my_tuple[0] = 'a'
    ~~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
>>> 




'''