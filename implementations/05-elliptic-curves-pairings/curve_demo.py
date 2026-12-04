"""BN254 group operations via py_ecc, not a production API."""
from py_ecc.optimized_bn128 import G1,G2,add,multiply,pairing,curve_order,Z1,eq

def bilinear(a,b):
    return pairing(multiply(G2,b),multiply(G1,a))==pairing(G2,G1)**((a*b)%curve_order)
