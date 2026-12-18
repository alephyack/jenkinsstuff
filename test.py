import main


def test_add():
    assert main.add(5, 3) == 8


if __name__ == "__main__":
    test_add()
    print("All tests passed!")
