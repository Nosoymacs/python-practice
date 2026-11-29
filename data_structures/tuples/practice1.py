# Exercise 1
# Write a function that receives a tuple of integers and 
# returns the sum of its items.

print("--- Exercise 1 ---\n")

def total(x):
    return sum(x)

numbers = (10, 20, 30, 40)

print(total(numbers))

# Exercise 2 
# Write a function that receives a tuple and 
# returns a new tuple with the same items in reverse order.

print("\n--- Exercise 2 ---\n")

def reverse_order(x):
    inverted = x[::-1]
    return inverted

data = ("First", "Second", "Last")

print(reverse_order(data))

# Exercise 3 Write a function that receives a tuple of numbers and 
# returns a tuple with the smallest and the largest value

print("\n--- Exercise 3 ---\n")

def smallest_largest(x):
    return min(x), max(x)

numbers = (20, 99, 1, 65)

print(smallest_largest(numbers))