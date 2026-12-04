import vulnerable
import fixed

if __name__ == "__main__":
    print("Vulnerable accepts:", vulnerable.accepts(97))
    print("Fixed accepts:", fixed.accepts(97))
    assert vulnerable.accepts(97)
    assert not fixed.accepts(97)
