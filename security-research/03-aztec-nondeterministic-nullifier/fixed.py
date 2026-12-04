from vulnerable import accepts as unchecked

def accepts(index: int, leaf: int, spent: set[str]) -> bool:
    return 0 <= index < 256 and unchecked(index, leaf, spent)
