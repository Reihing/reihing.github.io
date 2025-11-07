
import pytest
from fuel import convert, gauge


def test_convert_fractions():
    assert convert("1/4") == 25
    assert convert("1/2") == 50
    assert convert("3/4") == 75
    with pytest.raises(ZeroDivisionError):
        convert("5/0")
    with pytest.raises(ValueError):
        convert("5/4")
    with pytest.raises(ValueError):
        convert("-4/5")
        
        
def test_gauge():         
    assert gauge(99) == "F"
    assert gauge(1) == "E"
    assert gauge(98) == "98%"
    assert gauge(2) == "2%"
    

# print(convert("1/4"))