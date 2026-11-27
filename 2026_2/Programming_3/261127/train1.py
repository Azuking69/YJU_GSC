def decorator(func):
    def wrap():
        print("ラッピング関数開始")
        func()
        print("ラッピング関数終了")

    return wrap


# func = decorator(test)  # test関数をラップする
@decorator
def test():
    print("テスト")


# テスト結果
test()