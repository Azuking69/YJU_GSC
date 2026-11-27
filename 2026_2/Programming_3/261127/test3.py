def my_decorator(func):
    return func


# closer function
def test():
    count = 0
    msg = "GSC"
    # nested function
    def inner_function():
        nonlocal count
        count += 1
        print(f"count: {count}, msg: {msg}")

    return inner_function

bar = test()  # call the outer function and get the inner function
foo = test()  # call the outer function and get the inner function
bar()  # call the inner function
# print(bar.__closure__)  # check the closure of bar
print([c.cell_contents for c in bar.__closure__])  # check the closure of bar


# bar()  # call the inner function
# bar()  # call the inner function again
# foo()  # call the inner function
