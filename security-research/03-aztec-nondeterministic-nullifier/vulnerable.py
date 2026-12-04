from hashlib import sha256

def nullifier(index: int) -> str:
    return sha256(str(index).encode()).hexdigest()

def accepts(index: int, leaf: int, spent: set[str]) -> bool:
    return index >= 0 and (index & 255) == leaf and nullifier(index) not in spent
