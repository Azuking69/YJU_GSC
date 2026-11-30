from functools import wraps

def d1(func):
    @wraps(func) # func의 __name__, __doc__을 wrap에 복사
    def wrap(*args, **kwargs): # 사용자 -> 매개변수의 종류에 상관없이...
        print("D1 알고리즘 추가 - 1")
        if session:
            func(*args, **kwargs) # Unpacking
        return
    
        print("D1 알고리즘 추가 - 2")

    return wrap


def d2(func):
    @wraps(func) # func의 __name__, __doc__을 wrap에 복사
    def wrap(*args, **kwargs): # 사용자 -> 매개변수의 종류에 상관없이...
        print("D2 알고리즘 추가 - 1")
        func(*args, **kwargs) # Unpacking
        print("D2 알고리즘 추가 - 2")

    return wrap


def d3(func):
    @wraps(func) # func의 __name__, __doc__을 wrap에 복사
    def wrap(*args, **kwargs): # 사용자 -> 매개변수의 종류에 상관없이...
        print("D3 알고리즘 추가 - 1")
        func(*args, **kwargs) # Unpacking
        print("D3 알고리즘 추가 - 2")

    return wrap


@d3
@d2
@d1
def test(): # test = decorator(test) - wrap
    print("테스트 함수 실행")


test()