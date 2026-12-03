"""Лабораторная работа № 7 — калькулятор скидок в Steam."""

def calculate_discounted_price(price, discount):
    """Возвращает цену после скидки в процентах."""
    if price < 0:
        raise ValueError("Цена не может быть отрицательной.")
    if not 0 <= discount <= 100:
        raise ValueError("Скидка должна быть от 0 до 100%.")
    return price - price * discount / 100


def main():
    # Исходные данные проекта (вариант C из методички).
    price = 2000
    discount = 50
    final_price = calculate_discounted_price(price, discount)

    print("Калькулятор скидок Steam")
    print(f"Изначальная цена: {price:.2f} руб.")
    print(f"Скидка: {discount}%")
    print(f"Итоговая цена: {final_price:.2f} руб.")


if __name__ == "__main__":
    main()
