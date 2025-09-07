import math

class Vector2():
    def __init__(self, x=0,y=0):
        self.x = x
        self.y = y
    
    def __add__(self, otherVec):
        return Vector2(self.x + otherVec.x, self.y + otherVec.y)
    
    def __sub__(self, otherVec):
        return Vector2(self.x-otherVec.x, self.y-otherVec.y)
    
    def __mul__(self, constant):
        return Vector2(self.x * constant, self.y * constant)
    
    def __rmul__(self, constant):
        return Vector2(self.x * constant, self.y * constant)
    
    def __truediv__(self, constant):
        return Vector2(self.x/constant, self.y/constant)
    
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)
    
    def unitVector(self):
        mag = self.magnitude()
        return Vector2(self.x/mag, self.y/mag)
    
    def __str__(self):
        return(f"({self.x}, {self.y})")