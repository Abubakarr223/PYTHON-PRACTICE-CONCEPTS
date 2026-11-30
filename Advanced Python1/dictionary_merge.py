dict1 = {'a': 1, 'b': 2} 
dict2 = {'b': 3, 'c': 4} 
dict3 = {'c': 5, 'd': 6}
merged = dict1 | dict2 | dict3
print(merged)  # Output: {'a': 1, 'b': 3, 'c': 4} 