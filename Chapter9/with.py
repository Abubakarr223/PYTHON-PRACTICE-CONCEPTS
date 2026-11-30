f = open("chapter9/file.txt")

with open("chapter9/file.txt") as f:
    line = f.readline()
    while line:
        print(line, end="")
        line = f.readline()