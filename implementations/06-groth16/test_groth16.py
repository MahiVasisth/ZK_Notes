import pytest
pytest.importorskip('py_ecc')
from groth16 import *
def test_proof():
    # witness [1, public y, private x], y=x*x
    pk,vk=setup([[0,0,1]],[[0,0,1]],[[0,1,0]],1)
    proof=prove(pk,[1,9,3]); assert verify(vk,[9],proof)
    assert not verify(vk,[10],proof); assert not verify(vk,[P+9],proof)
    assert not verify(vk,[9],(add(proof[0],G1),proof[1],proof[2]))
    with pytest.raises(ValueError): prove(pk,[1,10,3])
