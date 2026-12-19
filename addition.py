def add(a,b):
    return a+b;

if __name__ == "__main__":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print("Addition:", add(num1, num2))
    
def test_add():
    assert add(2,3) == 5
    assert add(-2,7) == 5
    assert add(0,0) == 0
    assert add(-8,2) == -6
