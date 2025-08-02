import math
from curses.textpad import rectangle


class Shape:

    def area(self):
        pass

    def perimeter(self  ):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return math.pi*self.radius **2
    def perimeter(self  ):
        return 2*math.pi*self.radius


class Rectangle(Shape):

    def __init__(self,length,breath):
        self.length=length
        self.breath=breath

    def __eq__(self,other):
        if not isinstance(other,Rectangle):
            return False
        return self.breath==other.breath and self.length==other.length


    def area(self):
        return self.breath* self.length

    def perimeter(self):
        return (2*self.length)+(2*self.breath)


class Square(Rectangle):

    def __init__(self,side_length):
        super().__init__(side_length,side_length)

