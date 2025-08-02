
import pytest
import source.shapes as shapes


def test_area(my_rectangle):
    rectangle =my_rectangle
    assert rectangle.area()==20*30

def test_perimeter(my_rectangle):
    rectangle = my_rectangle
    assert rectangle.perimeter()==(20*2)+(30*2)


def test_not_equal(my_rectangle,wierd_rectangle):
    assert my_rectangle != wierd_rectangle
