print("\n**********HELLO Python**********")
print("Hello, Python!")
print("********************\n")

# Getting used to Python syntax:
# - No () around if-conditions, no {} for blocks — use indentation + ":"
# - Logical operators: "and", "or", "not"  (not &&, ||, !)
# - "else if" is written as "elif"

# ──────────────────────────────────────────────
print("**********CONDITIONALS**********")
x = int(input("Enter a number: "))
if x > 5:
    print(x, "is greater than 5")
else:
    print(x, "is not greater than 5")
print("*************************\n")


# ──────────────────────────────────────────────
# Python LIST — mutable and ordered.
# Assignment (other = my_list) does NOT copy; both names point to the same object in memory.
# Use slicing [:] or .copy() to get an independent copy.
print("**********LIST**********")
my_list = [1, 2, 3]
print("my_list:", my_list)

# Reference — changes affect both names
other_list_1 = my_list
other_list_1.append(4)
print("After appending 4 via other_list_1:")
print("  my_list:     ", my_list)       # [1, 2, 3, 4]
print("  other_list_1:", other_list_1)  # [1, 2, 3, 4]

my_list.pop(0)
print("After popping index 0 from my_list:")
print("  my_list:     ", my_list)       # [2, 3, 4]
print("  other_list_1:", other_list_1)  # [2, 3, 4]

# Shallow copy via slicing
other_list_2 = my_list[:]
other_list_2.append(5)
print("\nAfter appending 5 via slice-copy (other_list_2):")
print("  my_list:     ", my_list)       # [2, 3, 4]
print("  other_list_2:", other_list_2)  # [2, 3, 4, 5]

# Shallow copy via .copy()
other_list_3 = my_list.copy()
other_list_3.append(6)
print("\nAfter appending 6 via .copy() (other_list_3):")
print("  my_list:     ", my_list)       # [2, 3, 4]
print("  other_list_3:", other_list_3)  # [2, 3, 4, 6]
print("********************************\n")


# ──────────────────────────────────────────────
# Python TUPLE — immutable and ordered.
# Use when data should not change after creation.
print("**********TUPLE**********")
my_tuple = (1, 2, 3)
print("my_tuple:", my_tuple)
# my_tuple[0] = 4  # TypeError: 'tuple' object does not support item assignment
print("********************************\n")


# ──────────────────────────────────────────────
# SLICING  —  sequence[start:stop:step]
# stop index is exclusive.
print("**********SLICE**********")
nums = [0, 1, 2, 3, 4, 5]
print("nums:", nums)
print("nums[1:4] :", nums[1:4])    # [1, 2, 3]
print("nums[:3]  :", nums[:3])     # [0, 1, 2]
print("nums[2:5] :", nums[2:5])    # [2, 3, 4]
print("nums[::2] :", nums[::2])    # [0, 2, 4]  — every second element
print("nums[::-1]:", nums[::-1])   # [5, 4, 3, 2, 1, 0]  — reversed
print("**********************************\n")


# ──────────────────────────────────────────────
# FOR LOOP — "for item in iterable" (no index boilerplate needed)
print("**********FOR LOOP**********")
print("range(5):")
for i in range(5):
    print(" ", i)

print("iterating my_list:", my_list)
for item in my_list:
    print(" ", item)
print("********************************\n")


# ──────────────────────────────────────────────
# SETS — unordered collection of unique elements.
# Note: {} alone creates a dict, not a set — use set() for an empty set.
# Common uses:
#   1. Deduplicate a list
#   2. Set operations (union, intersection, difference)
#   3. O(1) membership checks
print("**********SETS**********")
my_set = {1, 2, 3}
print("my_set:", my_set)
my_set.add(4)
print("After add(4):", my_set)
print("2 in my_set:", 2 in my_set)  # O(1)
print("**********************************\n")


# ──────────────────────────────────────────────
# DICTIONARY — unordered key-value pairs, O(1) lookups by key.
print("**********DICTIONARY**********")
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print("my_dict:", my_dict)

print("\nAccess by key — my_dict['name']:", my_dict["name"])

my_dict["country"] = "USA"
print("\nAfter adding 'country': 'USA':")
print("  my_dict:", my_dict)

del my_dict["age"]
print("\nAfter deleting 'age':")
print("  my_dict:", my_dict)

# .keys() / .values() return view objects; wrap in list() to display or index.
print("\nKeys  :", list(my_dict.keys()))
print("Values:", list(my_dict.values()))
print("**********************************\n")


# ──────────────────────────────────────────────
# FUNCTIONS
print("**********FUNCTIONS**********")

def foo1(num1, num2):
    return num1 + num2

print("foo1(2, 3):", foo1(2, 3))  # 5


def foo2(num1, num2=10):
    """Returns (sum, difference). num2 defaults to 10."""
    return num1 + num2, num1 - num2

print("foo2(5, 8)  :", foo2(5, 8))   # (13, -3) — explicit num2
print("foo2(5)     :", foo2(5))       # (15, -5) — default num2=10 in action

result_sum, result_diff = foo2(5, 8)
print("Unpacked — sum:", result_sum, " diff:", result_diff)


# Higher-order functions: functions that return functions (closures)
def outer_func(num1):
    def inner_func(num2):
        return num1 + num2   # num1 is captured from the enclosing scope
    return inner_func

add_5 = outer_func(5)
print("\nadd_5(10):", add_5(10))  # 15


# *args  — variable positional arguments (collected as a tuple)
# **kwargs — variable keyword arguments (collected as a dict)
def foo3(*args, **kwargs):
    print("  args  :", args)
    print("  kwargs:", kwargs)

print("\nfoo3(1, 2, 3, name='Alice', age=30):")
foo3(1, 2, 3, name="Alice", age=30)

# Unpacking into *args / **kwargs
sample_list = [1, 2, 3]
sample_dict = {"name": "Alice", "age": 30}

print("\nfoo3(*sample_list):")
foo3(*sample_list)   # args=(1,2,3), kwargs={}

print("\nfoo3(**sample_dict):")
foo3(**sample_dict)  # args=(), kwargs={'name':'Alice','age':30}

# Unpacking directly into print() — works for iterables
print("\nprint(*sample_list):", *sample_list)   # 1 2 3
# print(**sample_dict) would be a SyntaxError — keyword arguments
# are only valid inside function calls that accept them by name.
print("********************\n")


# ──────────────────────────────────────────────
# LAMBDA — anonymous single-expression function
print("**********LAMBDA**********")
add = lambda x, y: x + y
print("add(5, 10):", add(5, 10))  # 15
print("**********************************\n")


# ──────────────────────────────────────────────
# MAP & FILTER
# map(fn, iterable)    — applies fn to every element, returns a lazy iterator
# filter(fn, iterable) — keeps elements where fn returns True, lazy iterator
print("**********MAP & FILTER**********")
nums = [1, 2, 3, 4, 5]

squared  = list(map(lambda x: x ** 2, nums))
even_nums = list(filter(lambda x: x % 2 == 0, nums))

print("nums     :", nums)
print("squared  :", squared)    # [1, 4, 9, 16, 25]
print("even_nums:", even_nums)  # [2, 4]
print("**********************************\n")


# ──────────────────────────────────────────────
# LIST COMPREHENSIONS
# The idiomatic Python alternative to map() and filter().
# Syntax: [expression for item in iterable if condition]
# The "if condition" part is optional.
# In DSA, you'll reach for these constantly — they're faster to write
# and more readable than constructing lists with loops or map/filter.
print("**********LIST COMPREHENSIONS**********")

nums = [1, 2, 3, 4, 5]

# Basic — equivalent to map(lambda x: x**2, nums)
squared = [x ** 2 for x in nums]
print("squared          :", squared)   # [1, 4, 9, 16, 25]

# With filter condition — equivalent to filter(lambda x: x%2==0, nums)
evens = [x for x in nums if x % 2 == 0]
print("evens            :", evens)     # [2, 4]

# Combined transform + filter — where map/filter starts getting awkward
squared_evens = [x ** 2 for x in nums if x % 2 == 0]
print("squared evens    :", squared_evens)  # [4, 16]

# Nested — flatten a 2D matrix (common in grid/graph problems)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [val for row in matrix for val in row]
print("flattened matrix :", flat)      # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# DICT comprehension — same idea, produces a dictionary
squares_dict = {x: x ** 2 for x in range(1, 6)}
print("squares_dict     :", squares_dict)  # {1:1, 2:4, 3:9, 4:16, 5:25}

# SET comprehension — deduplicated results
words = ["apple", "banana", "avocado", "blueberry", "cherry"]
first_letters = {w[0] for w in words}
print("first_letters    :", first_letters)  # {'a', 'b', 'c'} (order may vary)

print("**********************************\n")


# ──────────────────────────────────────────────
# ERROR HANDLING
# try / except / finally — catch and handle exceptions gracefully
# raise               — deliberately throw an exception
print("**********ERROR HANDLING**********")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Caught ZeroDivisionError: cannot divide by zero.")
finally:
    print("'finally' always runs, error or not.")


def divide(num1, num2):
    if num2 == 0:
        raise ValueError("Cannot divide by zero.")
    return num1 / num2

try:
    divide(10, 0)
except ValueError as e:
    print("Caught ValueError:", e)

print("**********************************\n")