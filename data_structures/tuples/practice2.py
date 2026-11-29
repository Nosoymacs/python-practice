# Exercise 4
# Write a function that receives a list of tuples (name, grade) and returns 
# a tuple with the name of the student with the highest grade and that grade.

print("--- Exercise 4 ---\n")

def highest_grade(x):
    return max(x, key=lambda student: student[1])

grades = [("Max", 90), ("Mildred", 78), ("John", 92)]

print(highest_grade(grades))

# Exercise 5
# Write a function that receives a tuple with at least three items and returns 
# a tuple with the first item, a list with the middle items, and the last item.

print("\n--- Exercise 5 ---\n")

def split_tuple(x):
    if len(x) < 3:
        return "Not enough items"
    
    first, *middle, last = x

    return (first, middle, last)
    

letters = ("a", "b", "c", "d")
print(split_tuple(letters))

# Exercise 6 
# Write a function that receives a tuple and returns 
# a new tuple with the same items but without any duplicates, keeping the first occurrence of each item.

print("\n--- Exercise 6 ---\n")

def unique_tuple(x):
    result = []

    for item in x:
        if item not in result:
            result.append(item)
            
    return tuple(result)

countries = ("USA", "USA", "Mexico", "Canada", "Canada", "USA")

print(unique_tuple(countries))