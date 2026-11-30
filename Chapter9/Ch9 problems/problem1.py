f = open("poem.txt")

with open("poem.txt") as f:
    c = f.read() 

if ("Twinkle" in c):
    print("Twinkle is present in the poem")
else:
    print("Twinkle is not present in the poem")
