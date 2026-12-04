from typing import Any


class Test:

    def __init__(self) -> None:
        print(f"Construncor of Test is invoked")

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        print(f"Call id invoked: {args}, {kwargs}")

obj = Test()
obj(2, 3, k=10)  # Call id invoked: (2, 3), {'k': 10}