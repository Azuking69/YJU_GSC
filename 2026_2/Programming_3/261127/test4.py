def my_decorator(func):
    def wrap_func():
        func()

    return wrap_func

def test_1():
    print("test")