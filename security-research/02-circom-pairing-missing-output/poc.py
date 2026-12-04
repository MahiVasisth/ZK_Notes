import vulnerable
import fixed

if __name__ == "__main__":
    print("Vulnerable accepts:", vulnerable.accepts(9, 3))
    print("Fixed accepts:", fixed.accepts(9, 3))
    assert vulnerable.accepts(9, 3)
    assert not fixed.accepts(9, 3)
