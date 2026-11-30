class twoDvector:
    def __init__(self, i, j):
        self.i = i
        self.j = j

    def show(self):
        print(f"The vectors are {self.i}i, {self.j}j")

class threeDvector(twoDvector):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.k = k

    def show(self):
        print(f"The vectors are {self.i}i, {self.j}j, {self.k}")



a = twoDvector(21, 23)
a.show()
b = threeDvector(21, 23, 40)
b.show()
