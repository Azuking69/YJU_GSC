from functools import wraps

def decorator(func):
    @wraps(func) # func의 __name__, __doc__을 wrap에 복사
    def wrap(*args, **kwargs): # 사용자 -> 매개변수의 종류에 상관없이...
        print("알고리즘 추가 - 1")
        func(*args, **kwargs) # Unpacking
        print("알고리즘 추가 - 2")

    return wrap


@decorator
def test1(): # test1 = decorator(test1) - wrap
    """테스트 함수입니다"""

print(test1.__name__) # test1
print(test1.__doc__)  # None