def func(n):
    while n > 0:
        input_value = yield n
        n += input_value
        n -= 1


gen = func(12)
print(next(gen))
print(gen.send(3))
print(gen.send(0))
print(gen.send(13))
