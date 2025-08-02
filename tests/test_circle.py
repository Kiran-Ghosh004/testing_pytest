import pytest
import math
import source.shapes as shapes

class TestCircle:

    def setup_method(self,method):
        print(f"setting up {method}")
        self.circle=shapes.Circle(10)

    def teardown_method(self,method):
        print(f"tearing down {method} ")
        del self.circle

    def test_area(self):
        assert self.circle.area()==math.pi * self.circle.radius **2

    def test_perimeter(self):
        assert self.circle.perimeter()==math.pi*self.circle.radius *2


    def test_not_same_area_rectangle(self,my_rectangle):
        assert self.circle.area()!= my_rectangle.area()
