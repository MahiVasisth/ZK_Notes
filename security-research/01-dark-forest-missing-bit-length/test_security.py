import vulnerable
import fixed

def test_vulnerability():
    assert vulnerable.accepts(90, 1)

def test_fix():
    assert not fixed.accepts(90, 1)

def test_valid():
    assert vulnerable.accepts(2, 3)
    assert fixed.accepts(2, 3)

def test_rejection():
    assert not fixed.accepts(3, 2)
