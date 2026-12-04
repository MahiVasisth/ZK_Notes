import vulnerable
import fixed
from vulnerable import nullifier

if __name__ == "__main__":
    print("Vulnerable accepts:", vulnerable.accepts(263, 7, {nullifier(7)}))
    print("Fixed accepts:", fixed.accepts(263, 7, {nullifier(7)}))
    assert vulnerable.accepts(263, 7, {nullifier(7)})
    assert not fixed.accepts(263, 7, {nullifier(7)})
