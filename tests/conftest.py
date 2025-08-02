import pytest
import source.shapes as shapes

@pytest.fixture
def my_rectangle():
    return shapes.Rectangle(20,30)

@pytest.fixture
def wierd_rectangle():
    return shapes.Rectangle(5,6)