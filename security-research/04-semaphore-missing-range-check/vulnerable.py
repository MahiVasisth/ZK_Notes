P = 97

def verifier(group_id: int) -> bool:
    return 0 <= group_id < P

def accepts(group_id: int) -> bool:
    # Group registration omits the verifier's scalar range requirement.
    return group_id >= 0
