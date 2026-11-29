# Exercise 7 
# Write a function that receives a list of tuples (x, y) representing points and returns 
# the point closest to the origin (0, 0).

print("--- Exercise 7 ---\n")

def closest_to_origin(points):
    if not points:
        return None
    
    return min(points, key=lambda point: point[0]**2 + point[1]**2)

coordinates = [(8, 3), (3, 5), (0, 1), (6, 9)]

print(closest_to_origin(coordinates))
print(type(closest_to_origin(coordinates)))

# Exercise 8 
# Write a function that receives a list of tuples (name, grade) and returns 
# a tuple of two lists: the names of the students with a grade of 6 or higher, and the names of the rest.

print("\n--- Exercise 8 ---\n")

def separate_students(students):
    passed = []
    failed = []

    for name, grade in students:
        if grade >= 6:
            passed.append(name)
        else:
            failed.append(name)

    return (passed, failed)

grades = [("Max", 9), ("Mildred", 7), ("John", 4)]

print(separate_students(grades))
print(type(separate_students(grades)))

# Exercise 9 
# Write a function that receives two tuples of the same length and returns 
# a list of tuples, where each tuple pairs the items that are in the same position in both.

print("\n--- Exercise 9 ---\n")

def pair(t1, t2):
    return list(zip(t1, t2))

names = ("Max", "Mildred", "John")
ages = (21, 19, 25)

print(pair(names, ages))