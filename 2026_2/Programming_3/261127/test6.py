bar = [10, 20, 30]
foo = {"k1": "yju", "k2": "gsc"}

def test(k2 = 0, k1 = 1):
    print(k1, k2)

test(**foo)  # unpacking dict