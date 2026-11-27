def my_decorator(func):
    def wrap_func():
        print("랩핑 함수 시작")
        func()
        print("랩핑 함수 종료")

    return wrap_func


@my_decorator # -> test_1 = my_decorator(test_1)
def test_1():
    print("test 1")


@my_decorator
def test_2():
    print("test 2")


# test_1 = my_decorator(test_1)
test_1()

# test_2 = my_decorator(test_2)
test_2()