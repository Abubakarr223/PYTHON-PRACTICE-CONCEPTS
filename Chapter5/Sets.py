s1 = {7,8,9,10}
s2 = {1,2,3,10}

print(s1.union(s2))
print(s1.intersection(s2))
print({7,8}.issubset(s1))
print(s2.issuperset({1,2}))

print(s1.pop())