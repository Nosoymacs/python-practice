# 1. WHAT IS A DICTIONARY
# A collection of key-value pairs. You look up a value by its key, not by a position.
# It is mutable. Since Python 3.7 it keeps the order in which items were added.

student = {"name": "Max", "age": 21, "active": True}
empty = {}
also_empty = dict()

# Keys must be unique and immutable (strings, numbers, tuples).
# Values can be anything, and can repeat.

# 2. READING VALUES
print(student["name"])           # Max
# student["email"] would raise KeyError: that key does not exist

print(student.get("name"))       # Max
print(student.get("email"))      # None: get never raises KeyError
print(student.get("email", "no email"))   # no email: a default value

# 3. CHECKING A KEY
print("name" in student)         # True: it checks KEYS, not values
print("email" in student)        # False
print("Max" in student)          # False: "Max" is a value, not a key
print(len(student))              # 3: number of pairs

# 4. ADDING AND CHANGING
student["email"] = "max@mail.com"    # new key: it is added
student["age"] = 22                  # existing key: its value is replaced
print(student)

student.update({"age": 23, "city": "Guadalajara"})   # several at once
print(student)

# 5. REMOVING
removed = student.pop("city")          # removes the key AND returns its value
print(removed)                         # Guadalajara
print(student.pop("zip", None))        # None: with a default it does not raise KeyError

del student["email"]                   # removes by key, returns nothing
# del student["zip"] would raise KeyError

last = student.popitem()               # removes AND returns the last pair as a tuple
print(last)                            # ('active', True)

student.clear()                        # empties the dictionary
print(student)                         # {}

# 6. KEYS, VALUES AND ITEMS
grades = {"Ana": 9.5, "Luis": 8.0, "Sofia": 10}

print(list(grades.keys()))      # ['Ana', 'Luis', 'Sofia']
print(list(grades.values()))    # [9.5, 8.0, 10]
print(list(grades.items()))     # [('Ana', 9.5), ('Luis', 8.0), ('Sofia', 10)]
# items() gives tuples (key, value), so unpacking from the tuples guide applies here

# 7. VIEWS ARE LIVE, AND keys() BEHAVES LIKE A SET
# keys(), values() and items() are LIVE views, not copies: they follow the dictionary.
d1 = {"a": 1, "b": 2, "c": 3}
view = d1.keys()
d1["z"] = 26
print(list(view))               # ['a', 'b', 'c', 'z']: the view changed too

# keys() can be used with set operators to compare dictionaries
d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 20, "c": 30, "d": 40}
print(d1.keys() & d2.keys())    # {'b', 'c'}: keys in both
print(d1.keys() - d2.keys())    # {'a'}: keys only in d1
print(d1.keys() | d2.keys())    # {'a', 'b', 'c', 'd'}: all keys

# 8. LOOPING
for name in grades:                      # looping a dict gives its KEYS
    print(name)

for name in grades.keys():               # same, but more explicit
    print(name)

for grade in grades.values():
    print(grade)

for name, grade in grades.items():       # key and value together (the most common)
    print(name, grade)

# 9. COUNTING WITH A DICTIONARY (very common pattern)
# This is the natural tool to count how many times each item appears.

letters = ["a", "b", "a", "c", "b", "a"]
counts = {}
for letter in letters:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)    # {'a': 3, 'b': 2, 'c': 1}

# 10. GROUPING WITH setdefault
# setdefault(key, default): returns the value if the key exists;
# if not, it adds the key with the default and returns it.

words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = {}
for word in words:
    by_letter.setdefault(word[0], []).append(word)
print(by_letter)
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}

# 11. CREATING DICTIONARIES FROM OTHER DATA
names = ["Ana", "Luis", "Sofia"]
ages = [20, 22, 21]

print(dict(zip(names, ages)))                   # {'Ana': 20, 'Luis': 22, 'Sofia': 21}
print(dict([("a", 1), ("b", 2)]))               # {'a': 1, 'b': 2}: from a list of tuples
print(dict.fromkeys(["x", "y", "z"], 0))        # {'x': 0, 'y': 0, 'z': 0}: same value for all
print(dict(name="Max", age=21))                 # {'name': 'Max', 'age': 21}: keyword arguments
# With keyword arguments the keys must be valid names, so they are always strings.

# 12. DICTIONARY COMPREHENSION
squares = {n: n * n for n in range(1, 5)}
print(squares)                                  # {1: 1, 2: 4, 3: 9, 4: 16}

passed = {name: g for name, g in grades.items() if g >= 9}
print(passed)                                   # {'Ana': 9.5, 'Sofia': 10}

inverted = {v: k for k, v in {"a": 1, "b": 2}.items()}
print(inverted)                                 # {1: 'a', 2: 'b'}

# 13. COMBINING TWO DICTIONARIES
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 30}

print(d1 | d2)          # {'a': 1, 'b': 20, 'c': 30}: a NEW dict; d2 wins on repeated keys
print({**d1, **d2})     # same result, older syntax
d1.update(d2)           # changes d1 in place
print(d1)               # {'a': 1, 'b': 20, 'c': 30}

base = {"a": 1}
base |= {"b": 2}        # |= updates in place, like update()
print(base)             # {'a': 1, 'b': 2}

# 14. USEFUL BUILT-IN FUNCTIONS WITH DICTIONARIES
scores = {"Ana": 9.5, "Luis": 8.0, "Sofia": 10}

print(max(scores))                              # Sofia: max compares the KEYS (alphabetical)
print(max(scores, key=scores.get))              # Sofia: the key with the highest VALUE
print(min(scores, key=scores.get))              # Luis: the key with the lowest VALUE
print(sum(scores.values()))                     # 27.5
print(sorted(scores))                           # ['Ana', 'Luis', 'Sofia']: sorted keys
print(sorted(scores.items(), key=lambda pair: pair[1]))
# [('Luis', 8.0), ('Ana', 9.5), ('Sofia', 10)]: pairs sorted by value

ranking = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
print(ranking)         # [('Sofia', 10), ('Ana', 9.5), ('Luis', 8.0)]: highest first
print(ranking[:2])     # [('Sofia', 10), ('Ana', 9.5)]: the top 2

print(any(v == 10 for v in scores.values()))    # True
print(all(v >= 8 for v in scores.values()))     # True
print(list(reversed(scores)))                   # ['Sofia', 'Luis', 'Ana']: keys backwards

# 15. ** TO PASS A DICTIONARY AS NAMED ARGUMENTS
# You already used ** in functions (**kwargs). In a call, it unpacks a dictionary
# so each key becomes the name of an argument.

def greet(name, age):
    return f"{name} is {age}"

person = {"name": "Max", "age": 21}
print(greet(**person))             # Max is 21
# The keys must match the parameter names exactly.

# 16. NESTED DICTIONARIES
people = {
    "Ana": {"age": 20, "city": "Guadalajara"},
    "Luis": {"age": 22, "city": "Monterrey"},
}
print(people["Ana"]["city"])      # Guadalajara
people["Luis"]["age"] = 23
people["Sofia"] = {"age": 21, "city": "Puebla"}

# 17. COPY VS REFERENCE (same trap as lists)
a = {"x": 1}
b = a                  # NOT a copy: same dictionary
b["x"] = 99
print(a)               # {'x': 99}

c = a.copy()           # a real copy, but SHALLOW: inner lists/dicts are still shared
c["x"] = 1
print(a)               # {'x': 99}: a did not change

# 18. TUPLES AS KEYS
# Tuples are immutable, so they can be keys. Lists cannot.
distances = {("GDL", "MTY"): 900, ("GDL", "CDMX"): 540}
print(distances[("GDL", "CDMX")])    # 540
# {[1, 2]: "x"} would raise TypeError: unhashable type: 'list'

# 19. WHAT EACH OPERATION COSTS
# O(1) on average: d[key], d[key] = value, key in d, d.get(key), d.pop(key), len(d)
# O(n): looping, keys(), values(), items(), copy, in d.values(), dictionary comprehension
# O(n log n): sorted(d)
# Remember: "key in d" is O(1), but "value in d.values()" is O(n).
# This is why a dictionary is much faster than a list to look things up:
# "x in list" is O(n), "x in dict" is O(1).

# 20. THINGS TO AVOID
# - Reading with d[key] when the key may not exist: use d.get(key).
# - Adding or removing keys while looping over the dictionary: RuntimeError.
#   Loop over list(d) or build a new dictionary.
# - Checking "value in d" thinking it checks values: it checks keys.
# - Using b = a thinking it is a copy: use a.copy(), or copy.deepcopy(a) if it has inner lists.
# - Using a list as a key: TypeError.
# - Using a mutable default value in a function: def f(x, d={}) shares the dict between calls.
# - Forgetting that keys(), values() and items() are views: wrap them in list() if you need a list.

# 21. TOOLS 
# The collections module has Counter and defaultdict, which make the counting
# and grouping patterns of sections 9 and 10 shorter. We will see them in the plan.