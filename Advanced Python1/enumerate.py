l = [12, 234, 456, 245, 756, 241]
# index = 0

# for item in l:
#     index += 1
#     print(f"The item number in index {index} is {item}")

# This can be done like this

for index, item in enumerate(l):
    print(f"The item number in index {index} is {item}")
