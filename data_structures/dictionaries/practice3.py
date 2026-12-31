# Exercise 7
# Write a function that receives a list of words and returns a 
# dictionary that groups them by length: each key is a length and each value is the list of words with that length, in their original order.

print("--- Exercise 7 ---\n")


def group_by_length(words):
    grouped = {}

    for word in words:
        length = len(word)

        if length not in grouped:
            grouped[length] = []

        grouped[length].append(word)

    return grouped
        
data = ["sun", "moon", "sea", "forest", "sand", "day"]

print(group_by_length(data))

# Exercise 8
# Write a function that receives a dictionary of student names mapped to lists of grades and returns a 
# list of tuples (name, average) sorted from the highest average to the lowest.

print("\n--- Exercise 8 ---\n")

def rank_students(students):
    grades = []

    for key, value in students.items():
        grades.append((key, sum(value)/len(value)))

    return sorted(grades, key=lambda x: x[1], reverse=True)


grades_dict = {"Ana":[92, 94, 99], 
               "Luis":[77, 84, 82],
               "Carlos":[89, 61, 96]}

print(rank_students(grades_dict))

# Exercise 9
# Write a function that receives a list of integers and a target number and returns a 
# tuple with the indices of two different items that add up to the target, or None if no such pair exists.

print("\n--- Exercise 9 ---\n")

def find_two_sum(numbers, target):

    for index in range(len(numbers)):
        for subindex in range(len(numbers)):
            if index == subindex:
                continue
            if numbers[index] + numbers[subindex] == target:
                return numbers[index], numbers[subindex]

    return None

data = [7, 65, 3, 80, 5]

print(find_two_sum(data, 70))


