# Exercise 4
# Write a function that receives a list of integers and returns a 
# list of tuples (value, count) with each distinct value and how many times it appears, in order of first appearance.

print("--- Exercise 4 ---\n")

def count_occurrences(x):
    occurrences = {}

    for item in x:
        occurrences[item] = occurrences.get(item, 0) + 1

    return list(occurrences.items())

numbers = [99, 100, 100, 98, 99]

print(count_occurrences(numbers))

# Exercise 5
# Write a function that receives a string and returns 
# the first character that appears only once, or None if there is none.

print("\n--- Exercise 5 ---\n")

def only_once(string):
    occurrences = {}

    for letter in string:
        occurrences[letter] = occurrences.get(letter, 0) + 1

    for key, value in occurrences.items():
        if value == 1:
            return key

    return None

name = "Emiliano"

print(only_once(name))

# Exercise 6
# Write a function that receives two dictionaries of names mapped to numbers and returns 
# a new dictionary with only the names that appear in both, mapped to the sum of their two values.

print("\n--- Exercise 6 ---\n")

def sum_common_names(d1, d2):
    return {name: d1[name] + d2[name] for name in d1.keys() & d2.keys()}

sales1 = {"Max": 10000, "Mildred": 37000, "John": 500}
sales2 = {"Max": 6300, "Mildred": 58200, "Sofia": 7900}

print(sum_common_names(sales1, sales2))