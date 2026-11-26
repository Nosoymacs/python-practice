# Exercise 1
# Write a function that receives a list of integers
# and returns a new list with only the even numbers, keeping their original order.

print("--- Exercise 1 ---\n")

def even_numbers(x):
    return [n for n in x if n % 2 == 0]

numbers = [10, 3, 12, 7, 6]

print(even_numbers(numbers))

# Exercise 2 
# Write a function that receives a list of strings
# and returns the number of items that are longer than 3 characters.

print("\n--- Exercise 2 ---\n")

def longer_than_three(x):
    return len([item for item in x if len(item) > 3])

names = ["Max", "John", "Mildred"]

print(longer_than_three(names))

# Exercise 3 
# Write a function that receives a list and
# returns a new list with the first and last items swapped, without changing the original list.

print("\n--- Exercise 3 ---\n")

def swap_first_last(x):
    swapped = x.copy()
    swapped[0], swapped[-1] = swapped[-1], swapped[0]
    return swapped

data = ["first", "second", "last"]

print(swap_first_last(data))

# Exercise 4 
# Write a function that receives a list of numbers
# and returns the average of its items, or 0 if the list is empty.

print("\n--- Exercise 4 ---\n")

def avg(x):
    if not x:
        return 0
    return sum(x) / len(x)

grades = [8.4, 10, 9.3, 7.7]
empty = []

print(avg(grades))
print(avg(empty))