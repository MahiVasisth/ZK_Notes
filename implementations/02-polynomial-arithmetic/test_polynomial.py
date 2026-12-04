import pytest
from polynomial import *
def test_interpolation():
    assert interpolate([1,2,3],[6,11,18],97)==[3,2,1]
def test_division():
    assert divmod_poly(mul([1,2],[3,4],17),[1,2],17)==([3,4],[0])
def test_edges():
    assert mul([0],[1],17)==[0]
    assert evaluate([3,2,1],2,97)==11
    with pytest.raises(ValueError): interpolate([1,18],[2,3],17)
    with pytest.raises(ZeroDivisionError): divmod_poly([1],[0],17)
