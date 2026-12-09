# Exercise 1
# Write a function that receives a dictionary of names mapped to ages and 
# returns the name of the oldest person.

print("--- Exercise 1 ---\n")

def oldest(x):
    return max(x, key=x.get)

data = {"Max": 21, "Mildred": 19, "John": 25}

print(oldest(data))

# Exercise 2
# Write a function that receives a dictionary and 
# returns a new dictionary with its keys and values swapped.

print("\n--- Exercise 2 ---\n")

def swap(x):
    y = {}

    for key, value in x.items():
        y[value] = key

    return y

grades = {"Max": 93, "Mildred": 88, "John":75}

print(swap(grades))

# Exercise 3 
# Write a function that receives a list of words and 
# returns a dictionary that maps each word to its length.

print("\n--- Exercise 3 ---\n")

def mapped(x):
    length = {}
    
    for word in x:
        length[word] = len(word)

    return length


words = ["Hello", "Python", "USA", "Goku", ""]

print(mapped(words))