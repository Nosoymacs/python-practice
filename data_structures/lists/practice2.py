# Exercise 5 
# Write a function that receives a list of numbers and 
# returns the second largest value, without using sorted() or max() on the full list.

print("--- Exercise 5 ---\n")

def second_largest(x):
    if x[0] > x[1]:
        largest = x[0]
        second = x[1]
    else:
        largest = x[1]
        second = x[0]

    for n in x[2:]:
        if n > largest:
            second = largest
            largest = n
        elif n > second:
            second = n

    return second

numbers = [99, 6324, 72, 3, 521]

print(second_largest(numbers))

# Exercise 6 
# Write a function that receives a list of strings and 
# returns a new list with duplicates removed, keeping the first occurrence of each item.

print("\n--- Exercise 6 ---\n")

def remove_duplicates(x):
    without_duplicates = []

    for item in x:
        if item not in without_duplicates:
            without_duplicates.append(item)

    return without_duplicates

countries = ["USA", "Mexico", "USA", "Canada", "Canada"]

print(remove_duplicates(countries))

# Exercise 7
# Write a function that receives a list and an integer 'k' and 
# returns a new list rotated 'k' positions to the right, without changing the original list.

print("\n--- Exercise 7 ---\n")

def rotate(x, k):
    return x[-k:] + x[:-k]

numbers = [1, 2, 3, 4, 5]
letters = ["a", "b", "c"]

print(rotate(numbers, 2))
print(rotate(letters, 1))

# Exercise 8 
# Write a function that receives a list of lists of integers and 
# returns a single flat list with all the values, in order.

print("\n--- Exercise 8 ---\n")

def flatten_list(nested_list):
    return [num for sublist in nested_list for num in sublist]

matrix = [[1, 2 ,3],
          [4, 5, 6],
          [7, 8, 9]]

print(flatten_list(matrix))