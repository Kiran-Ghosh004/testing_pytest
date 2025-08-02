import pytest
import time
import source.my_functions as my_functions


def test_add():
    res=my_functions.add(1,4)
    assert res==5

def test_divide():
    res=my_functions.divide(10,2)
    assert res==5

def test_add_strings():
    res=my_functions.add("i love you ","kiran")
    assert res== "i love you kiran"


def test_divide_by_zero():
    with pytest.raises(ValueError):
        my_functions.divide(10,0)

@pytest.mark.slow
def test_very_slow():
    time.sleep(2)
    res = my_functions.divide(10, 2)
    assert res == 5

@pytest.mark.skip(reason="this feature is currently broken")
def test_add():
    assert my_functions.add(1,3)==4


@pytest.mark.xfail(reason="we know we cant divide by zero")
def test_divide_by_zero_broken():
    assert my_functions.divide(3,0)
