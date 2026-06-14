class SimpleRandom:
    """
    Генератор чисел.
    """

    def __init__(self):
        """
        Инициализирует генератор.
        """
        self.seed = id(self) % 2147483647
        self.a = 1103515245
        self.c = 12345
        self.m = 2147483648

    def _next(self):
        """
        Вычисляет следующее значение последовательности.
        """
        self.seed = (self.a * self.seed + self.c) % self.m
        return self.seed

    def randint(self, left, right):
        """
        Возвращает число из диапазона [left; right].
        """
        if left > right:
            left, right = right, left

        return left + (
            self._next() % (right - left + 1)
        )