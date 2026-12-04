import pytest
pytest.importorskip('py_ecc')
from curve_demo import *
def test_group(): assert eq(add(G1,G1),multiply(G1,2)); assert eq(multiply(G1,curve_order),Z1)
def test_pairing(): assert bilinear(3,5)
