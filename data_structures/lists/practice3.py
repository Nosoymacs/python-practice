# Exercise 9
# Write a function that receives a list of integers and returns 
# the length of the longest run of consecutive equal values.

print("--- Exercise 9 ---\n")

def longest_run(x):
    max_run = 0
    current_run = 0
    prev = None

    for n in x:
        if n == prev:
            current_run += 1
        else:
            current_run = 1
            prev = n

        if current_run > max_run:
            max_run = current_run

    return max_run

numbers = [1, 1, 2, 2, 2, 3, 4, 4]

print(longest_run(numbers))

# Exercise 10 
# Write a function that receives two lists of integers, each already sorted from smallest to largest, 
# and returns a single sorted list with all the values, without using sort() or sorted().

print("\n--- Exercise 10 ---\n")

def merge_sorted_lists(list1, list2):
    merged = []
    i = 0  # Pointer for list1
    j = 0  # Pointer for list2

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged

l1 = [1, 3, 5, 7, 9]
l2 = [2, 4, 6, 8, 10]

print(merge_sorted_lists(l1, l2))

# Exercise 11 
# Write a function that receives a list of lists of integers, where every inner list has the same length,
# and returns a new list of lists with rows and columns swapped.

print("\n--- Exercise 11 ---\n")

def transpose(matrix):
    if not matrix:
        return []

    transposed = []
    i = 0

    while i < len(matrix[0]):
        row = []

        for sublist in matrix:
            row.append(sublist[i])

        transposed.append(row)
        i += 1

    return transposed

data = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]

print(transpose(data))

# Exercise 12 
# Write a function that receives a list of integers and returns 
# a new list where each item is the product of all the other items in the list, without using division.

print("\n--- Exercise 12 ---\n")

def  product_except_self(x):
    n = len(x)
    result = [1] * n

    left = 1
    for i in range(n):
        result[i] = left
        left *= x[i]

    right = 1
    for i in range(n):
        j = n - 1 - i
        result[j] *= right
        right *= x[j]

    return result

data = [1, 2, 3]

print(product_except_self(data))