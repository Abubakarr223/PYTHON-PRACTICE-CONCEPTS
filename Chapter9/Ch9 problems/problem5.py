word1 = ["Donkey", "gande", "ganda", "bad"]

with open ("file.txt", "r") as f:
    content = f.read()
for word in word1:
    content = content.replace(word, "#" * len(word))

with open ("file.txt", "w") as f:
    f.write(content)