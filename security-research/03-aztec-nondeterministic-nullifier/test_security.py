import vulnerable
import fixed
from vulnerable import nullifier

def test_vulnerability():
    assert vulnerable.accepts(263, 7, {nullifier(7)})

def test_fix():
    assert not fixed.accepts(263, 7, {nullifier(7)})

def test_valid():
    assert vulnerable.accepts(7, 7, set())
    assert fixed.accepts(7, 7, set())

def test_rejection():
    assert not fixed.accepts(7, 7, {nullifier(7)})
