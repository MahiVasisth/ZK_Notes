import vulnerable
import fixed

def test_vulnerability():
    assert vulnerable.accepts(97)

def test_fix():
    assert not fixed.accepts(97)

def test_valid():
    assert vulnerable.accepts(96)
    assert fixed.accepts(96)

def test_rejection():
    assert not fixed.accepts(-1)
