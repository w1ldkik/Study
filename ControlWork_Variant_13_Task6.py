# Завдання 6. Варіант 13. Функції користувача та декомпозиція задач у Python
import math


def _is_valid_finite_number(value: object) -> bool:
    """Допоміжна перевірка, що значення є скінченним числом (int або float, не bool)."""
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value)


def calculate_total_cost(unit_price: float, quantity: int) -> float:
    """Обчислює загальну вартість покупки без знижки за ціною одиниці та кількістю."""
    if not _is_valid_finite_number(unit_price) or unit_price <= 0:
        raise ValueError("Ціна одного товару має бути додатним скінченним числом (> 0).")
    if not _is_valid_finite_number(quantity) or quantity <= 0:
        raise ValueError("Кількість одиниць товару має бути додатним числом (> 0).")

    total_cost = unit_price * quantity
    return total_cost


def calculate_discounted_cost(initial_cost: float, discount_percent: float) -> float:
    """Обчислює вартість після знижки у відсотках [0..100]."""
    if not _is_valid_finite_number(initial_cost) or initial_cost < 0:
        raise ValueError("Початкова вартість має бути невід'ємним скінченним числом (>= 0).")
    if not _is_valid_finite_number(discount_percent) or not (0.0 <= discount_percent <= 100.0):
        raise ValueError("Відсоток знижки має бути у межах від 0 до 100 включно.")

    discounted = initial_cost * (1.0 - discount_percent / 100.0)
    return discounted


def process_purchase(unit_price: float, quantity: int, discount_percent: float) -> tuple[float, float]:
    """Декомпозиція обчислення покупки: повертає (вартість_без_знижки, вартість_зі_знижкою)."""
    base_cost = calculate_total_cost(unit_price, quantity)
    final_cost = calculate_discounted_cost(base_cost, discount_percent)
    return base_cost, final_cost


def run_tests() -> None:
    """Перевірка функцій на типових, граничних та некоректних вхідних даних."""
    # 1. Типовий випадок: ціна 250.0, кількість 3 -> 750.0; знижка 15% -> 637.5
    c0, c1 = process_purchase(250.0, 3, 15.0)
    assert math.isclose(c0, 750.0) and math.isclose(c1, 637.5)

    # 2. Граничний випадок: нульова знижка (0%)
    g0, g1 = process_purchase(120.0, 2, 0.0)
    assert math.isclose(g0, 240.0) and math.isclose(g1, 240.0)

    # 3. Граничний випадок: максимальна знижка (100%)
    m0, m1 = process_purchase(99.5, 4, 100.0)
    assert math.isclose(m0, 398.0) and math.isclose(m1, 0.0)

    print("=== Тестування функцій Завдання 6 пройдено успішно ===")
    print(f"  Тест 1 (ціна=250.0, к-сть=3, знижка=15%): початкова={c0:.2f}, зі знижкою={c1:.2f}")
    print(f"  Тест 2 (ціна=120.0, к-сть=2, знижка=0%):  початкова={g0:.2f}, зі знижкою={g1:.2f}")
    print(f"  Тест 3 (ціна=99.5,  к-сть=4, знижка=100%): початкова={m0:.2f}, зі знижкою={m1:.2f}")

    # Перевірка некоректних даних
    invalid_cases = [
        (-10.0, 2, 10.0, "від'ємна ціна"),
        (100.0, 0, 10.0, "нульова кількість"),
        (100.0, 2, -5.0, "від'ємна знижка"),
        (100.0, 2, 120.0, "знижка > 100%"),
    ]
    for p, q, d, label in invalid_cases:
        try:
            process_purchase(p, q, d)
            assert False, f"Очікувалася помилка ValueError для: {label}"
        except ValueError as err:
            print(f"  Некоректний випадок ({label}) коректно відхилено: {err}")
    print()


def main() -> None:
    run_tests()

    try:
        price = float(input("Введіть ціну одного товару: ").strip().replace(",", "."))
        qty = int(input("Введіть кількість одиниць товару: ").strip())
        discount = float(input("Введіть відсоток знижки (0..100): ").strip().replace(",", "."))

        base_total, discounted_total = process_purchase(price, qty, discount)
        print(f"\nЗагальна вартість без знижки: {base_total:.2f}")
        print(f"Вартість після знижки ({discount:.2f}%): {discounted_total:.2f}")
    except ValueError as err:
        print(f"Помилка введення або перевірки даних: {err}")


if __name__ == "__main__":
    main()