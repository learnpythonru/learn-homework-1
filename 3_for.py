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
    data = [
        {'product': 'iPhone 12', 'items_sold': [363, 500, 224, 358, 480, 476, 470, 216, 270, 388, 312, 186]},
        {'product': 'Xiaomi Mi11', 'items_sold': [317, 267, 290, 431, 211, 354, 276, 526, 141, 453, 510, 316]},
        {'product': 'Samsung Galaxy 21', 'items_sold': [343, 390, 238, 437, 214, 494, 441, 518, 212, 288, 272, 247]},
    ]

    for item in data:
        total_sales = sum(item['items_sold'])
        item['total_sales'] = total_sales
        print(f"Суммарные продажи {item['product']}: {total_sales}")

    for item in data:
        average_sales = sum(item['items_sold']) / len(item['items_sold'])
        item['average_sales'] = average_sales
        print(f"Средние продажи {item['product']}: {average_sales:.2f}")

    total_sales_all = sum(item['total_sales'] for item in data)
    print(f"Суммарные продажи всех товаров: {total_sales_all}")

    num_months = len(data[0]['items_sold'])
    average_sales_all = total_sales_all / (len(data) * num_months)
    print(f"Средние продажи всех товаров: {average_sales_all:.2f}")

if __name__ == "__main__":
    main()
