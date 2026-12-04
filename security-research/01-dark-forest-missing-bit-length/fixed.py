from vulnerable import accepts as unchecked, BITS

def accepts(a: int, b: int) -> bool:
    return 0 <= a < (1 << BITS) and 0 <= b < (1 << BITS) and unchecked(a, b)
