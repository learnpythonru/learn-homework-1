import pandas as pd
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
    """
    Эта функция вызывается автоматически при запуске скрипта в консоли
    В ней надо заменить pass на ваш код
    """

    data =   [
    {'product': 'iPhone 12', 'items_sold': [363, 500, 224, 358, 480, 476, 470, 216, 270, 388, 312, 186]},
    {'product': 'Xiaomi Mi11', 'items_sold': [317, 267, 290, 431, 211, 354, 276, 526, 141, 453, 510, 316]},
    {'product': 'Samsung Galaxy 21', 'items_sold': [343, 390, 238, 437, 214, 494, 441, 518, 212, 288, 272, 247]},
    ]

    df = pd.DataFrame(data)

    df_exploded = df.explode('items_sold')

    total_sales_by_product = df_exploded.groupby('product')['items_sold'].sum()
    print("Суммарное количество продаж для каждого товара")
    print(total_sales_by_product)
    print()

    avg_sales_by_product = df_exploded.groupby('product')['items_sold'].mean()
    print("Среднее количество продаж для каждого товара")
    print(avg_sales_by_product)
    print()

    total_sales_all_products = df_exploded['items_sold'].sum()
    print("Суммарное количество продаж всех товаров")
    print(total_sales_all_products)
    print()

    avg_sales_all_products = df_exploded['items_sold'].mean()
    print("Среднее количество продаж всех товаров")
    print(avg_sales_all_products)
    print()

if __name__ == "__main__":
    main()
