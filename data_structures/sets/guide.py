# 1. WHAT IS A SET
# An unordered collection of UNIQUE items. It is mutable.
# It has no positions, so there is no indexing and no slicing.

colors = {"red", "green", "blue"}
numbers = {1, 2, 3, 3, 3}
print(numbers)           # {1, 2, 3}: repeated values are kept only once

# 2. CREATING SETS
empty = set()            # {} would create an empty DICTIONARY, not a set
print(type({}))          # <class 'dict'>
print(type(empty))       # <class 'set'>

print(set([1, 2, 2, 3]))      # {1, 2, 3}: from a list
print(set((4, 5, 5)))         # {4, 5}: from a tuple
print(set("banana"))          # {'b', 'a', 'n'}: from a string, one item per distinct character
print(set({"a": 1, "b": 2}))  # {'a', 'b'}: from a dictionary, its keys
# The order in which a set is printed may vary: do not depend on it.

# 3. ITEMS MUST BE IMMUTABLE
# Numbers, strings and tuples can be items. Lists and dictionaries cannot.
points = {(1, 2), (3, 4)}
print(points)
# {[1, 2], [3, 4]} would raise TypeError: unhashable type: 'list'

# 4. NO ORDER, NO INDEXING
# colors[0] would raise TypeError: 'set' object is not subscriptable
# A set does not remember the order in which you added the items.

# 5. CHECKING MEMBERSHIP (the main reason to use a set)
print("red" in colors)         # True
print("pink" in colors)        # False
print(len(colors))             # 3
# "x in set" is O(1). "x in list" is O(n). See section 18.

# 6. ADDING
letters = {"a", "b"}
letters.add("c")                    # adds ONE item
letters.add("a")                    # already there: nothing happens
letters.update(["d", "e", "a"])     # adds EVERY item of another collection
print(sorted(letters))              # ['a', 'b', 'c', 'd', 'e']

# 7. REMOVING
letters.remove("e")        # removes the item; KeyError if it is not there
letters.discard("z")       # removes the item; does NOTHING if it is not there
print(sorted(letters))     # ['a', 'b', 'c', 'd']

item = letters.pop()       # removes AND returns an ARBITRARY item (you cannot choose which)
print(item in letters)     # False
letters.clear()            # empties the set
print(letters)             # set()
# pop() on an empty set raises KeyError

# 8. LOOPING
for color in colors:       # the order is not guaranteed
    print(color)

for color in sorted(colors):   # sorted() gives a list in a predictable order
    print(color)

# 9. SET OPERATIONS
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)    # {1, 2, 3, 4, 5, 6}: union, items in a OR b
print(a & b)    # {3, 4}: intersection, items in BOTH
print(a - b)    # {1, 2}: difference, items in a but NOT in b
print(b - a)    # {5, 6}: it is not symmetric
print(a ^ b)    # {1, 2, 5, 6}: symmetric difference, items in ONE of them but not both

# The same operations as methods. Methods accept any iterable, not only sets:
print(a.union([7, 8]))             # {1, 2, 3, 4, 7, 8}
print(a.intersection([2, 3, 9]))   # {2, 3}
print(a.difference((1, 2)))        # {3, 4}
print(a.symmetric_difference(b))   # {1, 2, 5, 6}
# The operators (| & - ^) need both sides to be sets.
# All of them return a NEW set; a and b do not change.

# 10. UPDATING IN PLACE
c = {1, 2, 3}
c |= {3, 4}       # union in place         -> {1, 2, 3, 4}
c &= {2, 3, 4}    # intersection in place  -> {2, 3, 4}
c -= {4}          # difference in place    -> {2, 3}
c ^= {3, 5}       # symmetric difference   -> {2, 5}
print(c)

# 11. COMPARING SETS
small = {1, 2}
big = {1, 2, 3}

print(small <= big)               # True: small is a subset of big
print(small.issubset(big))        # True: same thing
print(big >= small)               # True: big is a superset of small
print(big.issuperset(small))      # True
print(small < big)                # True: a PROPER subset (they are not equal)
print(small < {1, 2})             # False: equal sets are not proper subsets
print({1, 2}.isdisjoint({3, 4}))  # True: they share nothing
print({1, 2, 3} == {3, 2, 1})     # True: order does not matter

# 12. REMOVING DUPLICATES FROM A LIST
data = [3, 1, 3, 2, 1]

print(set(data))                    # {1, 2, 3}: duplicates gone, order NOT kept
print(sorted(set(data)))            # [1, 2, 3]: a sorted list without duplicates
print(list(dict.fromkeys(data)))    # [3, 1, 2]: duplicates gone, FIRST-OCCURRENCE ORDER kept
# dict.fromkeys uses the items as keys, and a dictionary keeps insertion order.

# 13. SET COMPREHENSION
squares = {n * n for n in [-2, -1, 0, 1, 2]}
print(sorted(squares))    # [0, 1, 4]: repeated results are kept once

lengths = {len(word) for word in ["sun", "moon", "sea", "forest"]}
print(sorted(lengths))    # [3, 4, 6]

# 14. USEFUL BUILT-IN FUNCTIONS WITH SETS
values = {4, 1, 9, 3}

print(len(values))            # 4
print(min(values))            # 1
print(max(values))            # 9
print(sum(values))            # 17
print(sorted(values))         # [1, 3, 4, 9]: always returns a LIST
print(sorted(values, reverse=True))     # [9, 4, 3, 1]
print(any(v > 8 for v in values))       # True
print(all(v > 0 for v in values))       # True
print(list(values))                     # a list, in no predictable order
# A set has no reverse(), no sort(), no index() and no count().

# 15. FROZENSET
# An immutable set. It cannot change, so it can be a dictionary key
# or an item of another set.
fixed = frozenset([1, 2, 3])
print(fixed)                        # frozenset({1, 2, 3})
# fixed.add(4) would raise AttributeError
pairs = {frozenset({1, 2}): "first"}
print(pairs[frozenset({2, 1})])     # first: order does not matter
print(len({frozenset({1, 2}), frozenset({2, 1})}))   # 1: they are the same set

# 16. COPY VS REFERENCE (same trap as lists and dictionaries)
x = {1, 2}
y = x                  # NOT a copy: same set
y.add(3)
print(x)               # {1, 2, 3}

z = x.copy()           # a real copy (also set(x))
z.add(4)
print(x)               # {1, 2, 3}: x did not change

# 17. SETS AND DICTIONARIES
# A set is like a dictionary that only has keys. That is why "in" is so fast.
# keys() of a dictionary already supports these operators (see the dictionary guide).

# 18. WHAT EACH OPERATION COSTS
# O(1) on average: x in s, s.add(x), s.remove(x), s.discard(x), s.pop(), len(s)
# O(n): set(list), looping, copy, min, max, sum, sorted is O(n log n)
# a | b is O(len(a) + len(b)), a & b is O(min(len(a), len(b))), a - b is O(len(a))
# Looking up in a list is O(n), in a set it is O(1):
#   seen = []   ->   "x in seen" walks the list every time
#   seen = set() ->  "x in seen" is instant
# A set uses more memory than a list with the same items.

# 19. THINGS TO AVOID
# - Using {} to make an empty set: it is a dictionary. Use set().
# - Expecting order or positions: no indexing, no slicing, no "first item".
# - Putting lists or dictionaries inside a set: TypeError. Use tuples or frozenset.
# - Using remove() when the item may not be there: KeyError. Use discard().
# - Adding or removing items while looping over the set: RuntimeError.
#   Loop over a copy or build a new set.
# - Using set(list) when the order matters: it is lost. Use dict.fromkeys.
# - Using a = b thinking it is a copy: use a.copy().
# - Using pop() expecting a specific item: it removes an arbitrary one.
