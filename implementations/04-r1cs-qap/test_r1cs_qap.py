import pytest
from r1cs_qap import *
A=[[0,1,0,0],[0,0,1,0]]; B=[[0,1,0,0],[1,0,0,0]]; C=[[0,0,1,0],[-3,0,0,1]]
def test_valid():
    w=[1,4,16,19]; assert satisfied(A,B,C,w,97); assert qap(A,B,C,w,97)[-1]==[0]
def test_invalid():
    w=[1,4,15,19]; assert not satisfied(A,B,C,w,97); assert qap(A,B,C,w,97)[-1]!=[0]
def test_shape():
    with pytest.raises(ValueError): satisfied(A,B,C,[0,4,16,19],97)
