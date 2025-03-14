"""

Домашнее задание №1

Условный оператор: Возраст

* Попросить пользователя ввести возраст при помощи input и положить
  результат в переменную
* Написать функцию, которая по возрасту определит, чем должен заниматься пользователь:
  учиться в детском саду, школе, ВУЗе или работать
* Вызвать функцию, передав ей возраст пользователя и положить результат
  работы функции в переменную
* Вывести содержимое переменной на экран

"""


def determine_activity_by_age(age: int) -> str:
    if age < 6:
        activity = 'Детский сад'
    elif age < 17:
        activity = 'Школа'
    elif age < 21:
        activity = 'ВУЗ'
    elif age < 67:
        activity = 'Работа'
    elif age < 90:
        activity = 'Дом престарелых'
    else:
        activity = 'Гроб'

    return activity


def main():
    while True:
        value = input()
        if value == 'exist':
            break

        age = int(value)

        activity = determine_activity_by_age(age)

        print(f'Возраст - {age}, занятие - {activity}')


if __name__ == "__main__":
    main()
