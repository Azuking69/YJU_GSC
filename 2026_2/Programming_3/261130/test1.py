def bar():

    def foo():
        a = "kkk"
        print(f"foo:  {a}")
    return foo

bar()()
bar()()