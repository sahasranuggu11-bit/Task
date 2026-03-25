# Program to illustrate different set operations in Python

# Define two sets
E = {0, 2, 4, 6, 8}
N = {1, 2, 3, 4, 5}

# Union
union_set = E.union(N)

# Intersection
intersection_set = E.intersection(N)

# Difference (E - N)
difference_set = E.difference(N)

# Symmetric Difference
symmetric_difference_set = E.symmetric_difference(N)

# Display results
print("Union of E and N is", union_set)
print("Intersection of E and N is", intersection_set)
print("Difference of E and N is", difference_set)
print("Symmetric difference of E and N is", symmetric_difference_set)
