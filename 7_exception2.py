"""

Домашнее задание №1

Исключения: приведение типов

* Перепишите функцию discounted(price, discount, max_discount=20)
  из урока про функции так, чтобы она перехватывала исключения,
  когда переданы некорректные аргументы.
* Первые два нужно приводить к вещественному числу при помощи float(),
  а третий - к целому при помощи int() и перехватывать исключения
  ValueError и TypeError, если приведение типов не сработало.


не сильно понял в чем смысл этой задачи
"""
from typing import Tuple


def discounted(price, discount, max_discount=20)-> Tuple[float, float, int]:

    try:
        price_float = float(price)
    except (ValueError, TypeError):
        price_float = 0

    try:
        discount_float = float(discount)
    except (ValueError, TypeError):
        discount_float = 0

    try:
        max_discount_int = int(max_discount)
    except (ValueError, TypeError):
        max_discount_int = max_discount

    return price_float, discount_float, max_discount_int

if __name__ == "__main__":
    print(discounted(100, 2))
    print(discounted(100, "3"))
    print(discounted("100", "4.5"))
    print(discounted("five", 5))
    print(discounted("сто", "десять"))
    print(discounted(100.0, 5, "10"))
