"""

Домашнее задание №1

Цикл for: Продажи товаров

* Дан список словарей с данными по колличеству проданных телефонов
  [
    {'product': 'iPhone 12', 'items_sold': [363, 500, 224, 358, 480, 476, 470, 216, 270, 388, 312, 186]}, 
    {'product': 'Xiaomi Mi11', 'items_sold': [317, 267, 290, 431, 211, 354, 276, 526, 141, 453, 510, 316]},
    {'product': 'Samsung Galaxy 21', 'items_sold': [343, 390, 238, 437, 214, 494, 441, 518, 212, 288, 272, 247]},
  ]
* Посчитать и вывести суммарное количество продаж для каждого товара
* Посчитать и вывести среднее количество продаж для каждого товара
* Посчитать и вывести суммарное количество продаж всех товаров
* Посчитать и вывести среднее количество продаж всех товаров
"""

def main():

    school_info = [
        {'school_class': '4a', 'grades': [3, 3, 3, 3, 3]},
        {'school_class': '5b', 'grades': [4, 4, 4, 4, 4]},
        {'school_class': '6c', 'grades': [5, 5, 5, 5, 5]},
        {'school_class': '7z', 'grades': [2, 2, 2, 2, 2]},
    ]

    def count_avrg_school_grade(info):
        total_grade = 0
        amount_of_grades = 0

        for clas in info:
            total_grade += sum(clas['grades'])
            amount_of_grades += len(clas['grades'])

        average_grade = total_grade / amount_of_grades
        return f'Cредний школый балл: {average_grade}'

    def count_avrg_class_grade(info):
        class_grades = []

        for clas in info:
            average_grade = sum(clas['grades']) / len(clas['grades'])
            class_name = clas['school_class']
            class_grades.append(f'Средняя оценка класса {class_name}: {average_grade}')
        
        return '\n'.join(class_grades)

    print(count_avrg_school_grade(school_info))
    print(count_avrg_class_grade(school_info))

    
if __name__ == "__main__":
    main()
