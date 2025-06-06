"""

Домашнее задание №1

Условный оператор: Сравнение строк

* Написать функцию, которая принимает на вход две строки
* Проверить, является ли то, что передано функции, строками. 
  Если нет - вернуть 0
* Если строки одинаковые, вернуть 1
* Если строки разные и первая длиннее, вернуть 2
* Если строки разные и вторая строка 'learn', возвращает 3
* Вызвать функцию несколько раз, передавая ей разные праметры 
  и выводя на экран результаты

"""

from pickletools import string1


def main(string_1, string_2):
    """
    Эта функция вызывается автоматически при запуске скрипта в консоли
    В ней надо заменить pass на ваш код
    """
    # pass
    if (isinstance(string_1, str)) and (isinstance(string_2, str)):
      return 0
    elif (string_1 == string_2):
     return 1
    elif (string_1 != string_2) and (len(str(string_1)) > len(str(string_2))):
      if (string_1 != string_2) and (string_2 == 'learn'):
         return 3
      else:
         return 2
  
if __name__ == "__main__":
    main(string_1, string_2)

# results = main("Эта функция", "Эта функция") 
# print(results)

# print(main("Эта функция", 5))

# print(main("Эта функция ", "learn"))
