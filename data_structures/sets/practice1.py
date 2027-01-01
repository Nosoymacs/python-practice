# Exercise 1 
# Write a function that receives a 
# list of integers and returns the number of distinct values in it.

print("--- Exercise 1 ---\n")

def total_distinct_values(numbers):
    return len(set(numbers))

ages = [21, 21, 54, 87, 18, 18]

print(total_distinct_values(ages))

# Exercise 2
# Write a function that receives two lists of integers and returns a 
# sorted list with the values that appear in both, without duplicates.

print("\n--- Exercise 2 ---\n")

def in_both(l1, l2):
    return sorted(set(l1).intersection(l2))

first_list = [10, 20, 30, 40]
second_list = [30, 40, 50]

print(in_both(first_list, second_list))

# Exercise 3
# Write a function that receives a 
# string and returns True if all its characters are different, or False otherwise.

print("\n--- Exercise 3 ---\n")

def all_unique(text):
    return len(set(text)) == len(text)

print(all_unique("juan"))
print(all_unique("michelle"))