import main


def test_subtract():
    assert main.subtract(5, 3) == 2
    assert main.subtract(10, 5) == 5
    assert main.subtract(5, 5)==10 #intentional fail


if __name__ == "__main__":
    test_subtract()
    print("All tests passed!")
