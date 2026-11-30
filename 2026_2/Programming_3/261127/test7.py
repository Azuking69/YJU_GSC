import time
from functools import wraps

def get_proceesing_time(func):
    @wraps(func)
    def wrap(*args, **kwargs):
        start = time.perf_counter()
        func(*args, **kwargs)
        elap = time.time() - start
        print(f"소요 시간: {elap:.4f} 초")

    return wrap

@get_proceesing_time # test_1 = get_proceesing_time(test_1)
def test_1(): 
    [_ for _ in range(1_000_000)]


print(test_1.__name__)