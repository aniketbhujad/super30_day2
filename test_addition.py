from addition import add

def test_addition():
    assert add(10, 20) == 30
    assert add(5, 5) == 10
    assert add(-5, -3) == -8
    assert add(10, 0) == 10
    assert add(-5, 10) == 5

    print("All test cases passed!")