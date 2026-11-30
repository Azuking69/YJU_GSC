def decorator(func):
    def wrap(*args, **kwargs): # 사용자 -> 매개변수의 종류에 상관없이...
        print("알고리즘 추가 - 1")
        func(*args, **kwargs) # Unpacking
        print("알고리즘 추가 - 2")

    return wrap


@decorator
def test1():
    print("test1 함수 실행")

test1()


@decorator
def test2(msg):
    print(f"test2: {msg}")

test2()


@decorator
def test3():
    print("test3 함수 실행")

test3()

