from unittest.mock import patch
from src.service import Calculator

# ПЛОХОЙ ТЕСТ — мокирует внутреннюю реализацию
# def test_compute_bad():
#     calc = Calculator()
#     with patch.object(calc, '_add', return_value=5):
#         result = calc.compute(2, 3)
#         assert result == 5
        # После удаления _add — тест упадёт, хотя поведение не изменилось!

def test_compute() -> None:
    calc = Calculator()

    result = calc.compute(2, 3)
    assert result == 5

    result = calc.compute(-1, 1)
    assert result == 0

    result = calc.compute(0, 0)
    assert result == 0
