import pytest
from ntt import *
def test_roundtrip():
    a=[1,2,3,4]; assert transform(transform(a,4,17),4,17,True)==a
    assert transform(a,4,17)==[sum(v*pow(4,i*j,17) for j,v in enumerate(a))%17 for i in range(4)]
def test_convolution(): assert convolution([1,2],[3,4],4,17,4)==[3,10,8]
def test_invalid():
    with pytest.raises(ValueError): transform([1,2,3,4],1,17)
