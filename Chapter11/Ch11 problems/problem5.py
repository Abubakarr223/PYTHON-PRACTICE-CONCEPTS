# 5. Write a class vector representing a vector of n dimensions. Overload the + and * 
# operator which calculates the sum and the dot(.) product of them.

class threeDvector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = threeDvector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result
    
    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result

    def __str__(self):
        return f"Vector: {self.x}, {self.y}, {self.z}"

v1 = threeDvector(34, 54, 76)
v2 = threeDvector(75, 86, 23)
v3 = threeDvector(46, 53, 65)

print(v1 + v2)
print(v1 * v2)