# 1. WHAT IS A TUPLE
# An ordered collection of items that you CANNOT change (it is immutable).
# It looks like a list, but it uses parentheses and it is fixed once created.

point = (4, 7)
person = ("Max", 21, True)
empty = ()

# 2. A TUPLE WITH ONE ITEM NEEDS A COMMA
not_a_tuple = (5)      # this is just the number 5
one_item = (5,)        # this is a tuple
print(type(not_a_tuple))   # <class 'int'>
print(type(one_item))      # <class 'tuple'>

# The parentheses are optional: the comma is what makes the tuple.
same_point = 4, 7
print(same_point)      # (4, 7)

# 3. INDEXING AND SLICING (same as lists)
colors = ("red", "green", "blue", "yellow")

print(colors[0])       # red
print(colors[-1])      # yellow
print(colors[1:3])     # ('green', 'blue'): slicing returns a NEW tuple
print(colors[::-1])    # ('yellow', 'blue', 'green', 'red')

# 4. IMMUTABLE: YOU CANNOT CHANGE IT
# colors[0] = "pink"       -> TypeError: tuples do not support item assignment
# colors.append("pink")    -> AttributeError: tuples have no append
# Tuples have no append, insert, remove, pop, sort or reverse.

# To "change" a tuple you build a new one:
new_colors = colors + ("pink",)
print(new_colors)      # ('red', 'green', 'blue', 'yellow', 'pink')
print(colors)          # the original did not change

# 5. THE TWO METHODS A TUPLE HAS
letters = ("a", "b", "c", "b", "a", "b")

print(letters.count("b"))    # 3: how many times it appears
print(letters.index("b"))    # 1: position of the first match
print("c" in letters)        # True
print(len(letters))          # 6
# letters.index("z") would raise ValueError

# 6. LOOPING (same as lists)
for item in colors:
    print(item)

for position, item in enumerate(colors):
    print(position, item)

# 7. UNPACKING
# Takes the items of a tuple and puts each one in its own variable.

x, y = (4, 7)
print(x)    # 4
print(y)    # 7

name, age, active = person
print(name, age, active)     # Max 21 True

# The number of variables must match the number of items:
# a, b = (1, 2, 3)   -> ValueError: too many values to unpack

# 8. SWAPPING TWO VALUES
# This works because the right side is a tuple that gets unpacked.
a = 1
b = 2
a, b = b, a
print(a, b)    # 2 1

# 9. UNPACKING WITH *
# A variable with * takes all the items that are left, as a list.

first, *rest = (10, 20, 30, 40)
print(first)    # 10
print(rest)     # [20, 30, 40]

*start, last = (10, 20, 30, 40)
print(start)    # [10, 20, 30]
print(last)     # 40

first, *middle, last = (10, 20, 30, 40)
print(middle)   # [20, 30]

# 10. RETURNING SEVERAL VALUES FROM A FUNCTION
# A function that "returns two values" is really returning a tuple.

def min_and_max(numbers):
    return min(numbers), max(numbers)

result = min_and_max([4, 1, 9, 3])
print(result)            # (1, 9)

smallest, biggest = min_and_max([4, 1, 9, 3])
print(smallest, biggest)  # 1 9

# 11. TUPLES INSIDE LISTS
# Useful for records where each position has a meaning.

students = [("Ana", 9.5), ("Luis", 8.0), ("Sofia", 10)]

for student_name, grade in students:    # unpacking in the loop
    print(student_name, grade)

print(students[0])       # ('Ana', 9.5)
print(students[0][1])    # 9.5

# 12. CONVERTING
numbers_list = [1, 2, 3]
numbers_tuple = tuple(numbers_list)     # list -> tuple
back_to_list = list(numbers_tuple)      # tuple -> list
print(numbers_tuple)    # (1, 2, 3)
print(back_to_list)     # [1, 2, 3]

# 13. COMPARING TUPLES
# They are compared item by item, from left to right.
print((1, 2) == (1, 2))    # True
print((1, 2) < (1, 3))     # True: first items are equal, 2 < 3
print((2, 0) > (1, 9))     # True: 2 > 1 decides it

# 14. IMMUTABLE ONLY ON THE SURFACE
# A tuple cannot change WHICH items it holds, but if an item is a list,
# that list can still change.

box = ([1, 2], "x")
box[0].append(3)
print(box)    # ([1, 2, 3], 'x')
# box[0] = [9]   -> TypeError

# 15. OTHER USEFUL TOOLS
# sum, min, max, any, all and key= work with tuples exactly as with lists.

values = (4, 1, 9, 3)
print(sum(values), min(values), max(values))      # 17 1 9
print(any(v > 8 for v in values))                 # True

pairs = (("Ana", 9.5), ("Luis", 8))
print(max(pairs, key=lambda pair: pair[1]))       # ('Ana', 9.5)

# A comprehension builds a list, so wrap it in tuple() if you need a tuple
squares = tuple(v * v for v in values)
print(squares)                                    # (16, 1, 81, 9)

# zip pairs the items of several tuples (or lists) by position
names = ("Ana", "Luis")
grades = (9.5, 8)
print(tuple(zip(names, grades)))                  # (('Ana', 9.5), ('Luis', 8))

# 16. WHAT EACH OPERATION COSTS
# O(1): tuple[i], len(tuple)
# O(n): x in tuple, tuple.index(x), tuple.count(x), slicing,
#       tuple + tuple (it builds a new tuple), tuple(list)
# Since a tuple cannot change, "adding" an item always copies everything.

# 17. TUPLE OR LIST?
# Use a tuple for a fixed group of related values (a point, a record,
# the result of a function). Use a list for a collection that grows,
# shrinks or changes.

# 18. THINGS TO AVOID
# - Forgetting the comma in a tuple of one item: (5) is not a tuple.
# - Building a big tuple by adding items one by one in a loop:
#   each + copies the whole tuple. Use a list and convert at the end.
# - Unpacking with the wrong number of variables: ValueError.
# - Thinking a tuple with a list inside is fully frozen.