P = 97
BITS = 4

def accepts(a: int, b: int) -> bool:
    # Model of a bit-decomposition comparator with unchecked operands.
    shifted = (a + (1 << BITS) - b) % P
    return shifted < (1 << BITS)
