
def rem(l, word):
    n = []
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n


l = ["Abu", "Hamza", "Ali", 'krr',]
print(l)

n = str(input("Enter value: "))
print(rem(l, (n)))