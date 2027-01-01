# Exercise 4
# Write a function that receives two lists of integers and returns a
# sorted list with the values that appear in exactly one of the two lists.

print("--- Exercise 4 ---\n")

def symmetric_difference_sorted(l1, l2):
    return sorted(set(l1).symmetric_difference(l2))

x = [10, 20, 30, 40]
y = [30, 40, 50, 60]

print(symmetric_difference_sorted(x, y))

# Exercise 5
# Write a function that receives a list of words and returns the
# first word that appears for the second time, or None if no word repeats.

print("\n--- Exercise 5 ---\n")

def first_repeated_word(words):
    seen = set()

    for word in words:
        if word not in seen:
            seen.add(word)
        else:
            return word

    return None

countries = ["USA", "Mexico", "USA", "Canada", "Mexico"]
names = ["Max", "Michelle", "Juan"]

print(first_repeated_word(countries))
print(first_repeated_word(names))

# Exercise 6
# Write a function that receives two strings and returns True if they contain
# exactly the same distinct characters, regardless of order and repetitions, or False otherwise.

print("\n--- Exercise 6 ---\n")

def same_distinct_chars(string1, string2):
    return set(string1) == set(string2)

print(same_distinct_chars("read", "dear"))
print(same_distinct_chars("home", "hole"))
