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
    school = [{'school_class':'4a','scores': [3,4,5,2,2]},
    {'school_class':'5b','scores': [5,4,3,5,4]},
    {'school_class':'6c','scores':[3,4,2,3,4]}]
    len_all = 0
    sum_all = 0
    for n in range(len(school)):
        sum_class = 0
        for i in school[n]['scores']:
            sum_class += i
            sum_all += i
        len_all += len(school[n]['scores'])
        len_class = len (school[n]['scores'])    
        avg_class = sum_class / len_class
        print(f'Средняя оценка в классе {school[n]["school_class"]} : {avg_class}')
    avg_all = sum_all / len_all
    print(f'Средняя оценка в школе: {avg_all:.2f}')

 
if __name__ == "__main__":
    main()
