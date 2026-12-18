print("five guys burgers")

def add(a, b):
    return a + b


def test_add():
    assert add(5, 3) == 8
    assert add(3, 5) == 1  # Intentional failure

if __name__ == "__main__":
   #main()
    test_add()
