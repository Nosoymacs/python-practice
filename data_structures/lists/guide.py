# 1. WHAT IS A LIST
# An ordered collection of items that you can change (it is mutable).
# It can hold any type, even mixed ones, and repeated values.

numbers = [10, 20, 30, 40, 50]
mixed = ["Max", 21, True, 3.5]
empty = []

# 2. INDEXING
# Positions start at 0. Negative positions count from the end.

print(numbers[0])     # 10: first
print(numbers[2])     # 30
print(numbers[-1])    # 50: last
print(numbers[-2])    # 40

# numbers[5] would raise IndexError: there is no position 5

# 3. SLICING
# list[start:stop:step] -> start included, stop NOT included. It returns a NEW list.

print(numbers[1:4])    # [20, 30, 40]
print(numbers[:3])     # [10, 20, 30]: from the beginning
print(numbers[2:])     # [30, 40, 50]: until the end
print(numbers[::2])    # [10, 30, 50]: every second item
print(numbers[::-1])   # [50, 40, 30, 20, 10]: reversed copy
print(numbers[:])      # a full copy
print(numbers[1:100])  # [20, 30, 40, 50]: slicing never raises IndexError

# 4. CHANGING A LIST
numbers[0] = 99        # replaces the item at a position
print(numbers)         # [99, 20, 30, 40, 50]

numbers[1:3] = [21, 31]    # replaces a slice
print(numbers)             # [99, 21, 31, 40, 50]

# 5. ADDING ITEMS
colors = ["red", "green"]

colors.append("blue")          # adds ONE item at the end
colors.insert(1, "yellow")     # inserts at a position, the rest moves to the right
colors.extend(["pink", "gray"])  # adds EVERY item of another list at the end
print(colors)   # ['red', 'yellow', 'green', 'blue', 'pink', 'gray']

colors.append(["a", "b"])      # append adds the whole list as ONE item
print(colors[-1])              # ['a', 'b']
colors.pop()                   # removes it

# 6. REMOVING ITEMS
last = colors.pop()            # removes AND returns the last item
print(last)                    # gray

first = colors.pop(0)          # removes AND returns the item at that position
print(first)                   # red

colors.remove("green")         # removes the FIRST item with that value
print(colors)                  # ['yellow', 'blue', 'pink']
# remove("black") would raise ValueError: it is not in the list

del colors[0]                  # removes by position, returns nothing
colors.clear()                 # empties the list
print(colors)                  # []

# 7. SEARCHING
letters = ["a", "b", "c", "b", "a", "b"]

print(letters.index("b"))      # 1: position of the first match
print(letters.count("b"))      # 3: how many times it appears
print("c" in letters)          # True: is it in the list?
print("z" in letters)          # False
# letters.index("z") would raise ValueError

# 8. LOOPING
for item in letters:
    print(item)

for position, item in enumerate(letters):    # position AND item together
    print(position, item)

# 9. COPY VS REFERENCE (the most common trap)
a = [1, 2, 3]
b = a                  # NOT a copy: both names point to the SAME list
b.append(4)
print(a)               # [1, 2, 3, 4]: a changed too!

c = a.copy()           # a real copy (also list(a) or a[:])
c.append(5)
print(a)               # [1, 2, 3, 4]: a did not change
print(c)               # [1, 2, 3, 4, 5]

# Functions receive the SAME list, not a copy:
def add_zero(items):
    items.append(0)

data = [1, 2]
add_zero(data)
print(data)            # [1, 2, 0]: the original changed

# 10. A COPY IS "SHALLOW"
# A copy of a list that contains lists still shares the inner lists.

matrix = [[1, 2], 
          [3, 4]]
shallow = matrix.copy()
shallow[0].append(99)
print(matrix)          # [[1, 2, 99], [3, 4]]: the inner list changed in both

# 11. COMBINING AND REPEATING
print([1, 2] + [3, 4])     # [1, 2, 3, 4]: a new list
print([0] * 5)             # [0, 0, 0, 0, 0]

# 12. USEFUL BUILT-IN FUNCTIONS
nums = [4, 1, 9, 3]
print(sum(nums))     # 17
print(min(nums))     # 1
print(max(nums))     # 9
print(len(nums))     # 4

# 13. WHAT EACH OPERATION COSTS
# O(1): instant, it does not depend on the size of the list
#   list[i], list.append(x), list.pop() (the last one), len(list)
# O(n): slower as the list grows, because Python may walk the whole list
#   x in list, list.index(x), list.count(x), list.remove(x),
#   list.insert(i, x), list.pop(0), a copy, sum, min, max
# Remember: "x in list" and pop(0) look innocent, but they are O(n).

# 14. THINGS TO AVOID
# - Using b = a thinking it is a copy: use a.copy().
# - Changing a list while looping over it: it skips items. Loop over a copy or build a new list.
# - Using a mutable default value in a function: def f(x, items=[]) shares the list between calls.
# - Reading by position without checking the length: IndexError.