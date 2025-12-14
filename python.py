print("Завдання 1")
class IntegerIterator:
    def __init__(self, start=1):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        value = self.current
        self.current += 1
        return value

class EvenFilterIterator:
    def __init__(self, baseIterator):
        self.baseIterator = baseIterator

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            value = next(self.baseIterator)
            if value % 2 == 0:
                return value

class SquareIterator:
    def __init__(self, baseIterator):
        self.baseIterator = baseIterator

    def __iter__(self):
        return self

    def __next__(self):
        value = next(self.baseIterator)
        return value ** 2


integerIterator = IntegerIterator()
evenIterator = EvenFilterIterator(integerIterator)
squareIterator = SquareIterator(evenIterator)

for _ in range(10):
    print(next(squareIterator))


print("Завдання 2")
