from fibonacci import fib


def test_fib():
    assert fib(0) == []
    assert fib(1) == [0]
    assert fib(8) == [0, 1, 1, 2, 3, 5, 8, 13]


if __name__ == "__main__":
    test_fib()
    print("ok")
