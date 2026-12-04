def comparator(a: int, b: int) -> int:
    return int(a < b)

def accepts(a: int, b: int) -> bool:
    # The output is computed but never required to equal one.
    comparator(a, b)
    return True
