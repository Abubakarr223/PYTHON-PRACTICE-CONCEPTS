# 7. Override the __len__() method on vector of problem 5 to display the dimension of the 
# vector.

class threeDvector:
    def __init__(self, l):
        self.l = l

    def __len__(self):
        return len(self.l)

v1 = threeDvector([34, 54, 76])

print(len(v1))