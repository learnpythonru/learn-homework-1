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
def get_result(s_1, s_2):
    if not isinstance(s_1, str) or not isinstance(s_2, str):
        answer = 0
    elif len(s_1) == len(s_2):
        answer = 1
    elif len(s_1) > len(s_2) and s_2 != 'learn':
        answer = 2
    elif len(s_1) != len(s_2) and s_2 == 'learn':
        answer = 3

    return answer

def main():
    number_itter = int(input('Введите сколько пар строк будем сравнивать: '))
    for i in range(0, number_itter):
        print("-" * 10, f'\n{i + 1} - пара')

        str_1 = input('Введите первую строку: ')
        str_2 = input('Введите вторую строку: ')
        result = get_result(str_1, str_2)
        print(result)

if __name__ == "__main__":
    main()
