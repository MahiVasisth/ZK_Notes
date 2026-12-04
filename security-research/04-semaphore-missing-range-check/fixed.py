from vulnerable import verifier

def accepts(group_id: int) -> bool:
    return verifier(group_id)
