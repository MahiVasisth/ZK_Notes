import vulnerable
import fixed

if __name__ == "__main__":
    print("Vulnerable accepts:", vulnerable.accepts(90, 1))
    print("Fixed accepts:", fixed.accepts(90, 1))
    assert vulnerable.accepts(90, 1)
    assert not fixed.accepts(90, 1)
