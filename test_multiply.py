from multiply import multiply

def test_multiply():
    assert multiply(10, 20) == 200
    assert multiply(5, 5) == 25
    assert multiply(-5, 3) == -15
    assert multiply(10, 0) == 0
    assert multiply(-5, -3) == 15

    print("All test cases passed!")