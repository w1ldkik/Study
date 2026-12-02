# Завдання 5. Варіант 13. Рекурсія в Python (сума парних натуральних чисел від 1 до N)


def sum_even_recursive(n: int) -> int:
    """Рекурсивно обчислює суму парних натуральних чисел від 1 до n включно."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("N має бути цілим невід'ємним числом (N >= 0).")

    # Найбільше парне число, яке не перевищує n
    even_n = n if n % 2 == 0 else n - 1

    # Базовий випадок: немає парних натуральних чисел <= n
    if even_n <= 0:
        return 0

    # Рекурсивний крок: поточне парне число + сума парних до (even_n - 2)
    return even_n + sum_even_recursive(even_n - 2)


def run_tests() -> None:
    """Перевірка базового, мінімального, непарного та контрольного випадків."""
    test_cases = [
        (0, 0, "Базовий випадок (N = 0 -> немає парних натуральних чисел)"),
        (1, 0, "Мінімальний випадок без парних чисел (N = 1 -> 0)"),
        (2, 2, "Мінімальний випадок з одним парним числом (N = 2 -> 2)"),
        (9, 20, "Непарна верхня межа (N = 9 -> 2 + 4 + 6 + 8 = 20)"),
        (10, 30, "Приклад з умови варіанта 13 (N = 10 -> 2+4+6+8+10 = 30)"),
    ]

    print("=== Тестування рекурсивної функції sum_even_recursive ===")
    for n_val, expected, desc in test_cases:
        actual = sum_even_recursive(n_val)
        assert actual == expected, f"Помилка для N={n_val}: {actual} != {expected}"
        print(f"  {desc}: фактичний результат = {actual}")

    # Перевірка некоректного від'ємного входу
    try:
        sum_even_recursive(-3)
        assert False, "Очікувався виняток ValueError для від'ємного N"
    except ValueError as err:
        print(f"  Перевірка некоректного входу (N = -3): коректно оброблено ({err})\n")


def main() -> None:
    run_tests()

    try:
        raw = input("Введіть ціле невід'ємне число N: ").strip()
        n_input = int(raw)
        total = sum_even_recursive(n_input)
        print(f"Сума парних натуральних чисел від 1 до {n_input}: S = {total}")
    except ValueError as err:
        print(f"Помилка: {err}")


if __name__ == "__main__":
    main()