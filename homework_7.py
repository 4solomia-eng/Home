# Створити ітератор, який генерує послідовність ступенів числа 2 (2^0, 2^1, 2^2...).

class Two:
    def __init__(self, max_number):
        self.max_number = max_number
        self.i = 0

    def __iter__(self):
        self.i = 0
        return self

    def __next__(self):
        if self.i > self.max_number:
            raise StopIteration
        result = 2 ** self.i
        self.i += 1
        return result

max_number = int(input("Введи максимальний степінь: "))

numbers = Two(max_number)

for num in numbers:
    print(num)
