# Generator function
def fibonacci(limit):
    a, b = 0, 1
    count = 0
    while count < limit:
        yield a
        a, b = b, a + b
        count += 1


# Consume the generator
for num in fibonacci(8):
    print(num, end=" ")
print()