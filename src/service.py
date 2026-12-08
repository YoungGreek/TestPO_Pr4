# Контекст: Дан «плохой» тест, мокирующий приватный метод.

class Calculator:
    def compute(self, a: int, b: int) -> int:
        # Рефакторинг: раньше было self._add(a, b), теперь — просто a + b
        return a + b

    # def _add(self, a, b):  # был раньше, теперь удалён!
    #     return a + b