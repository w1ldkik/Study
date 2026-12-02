# Завдання 3. Варіант 13. Циклічні алгоритми (цикли for та while)
import math


def sum_and_count_positive_for(numbers: list[int]) -> tuple[int, int]:
    """Завдання 3.1 (цикл for): обчислює суму та кількість додатних чисел (> 0)."""
    pos_sum = 0
    pos_count = 0

    for num in numbers:
        if num > 0:
            pos_sum += num
            pos_count += 1

    return pos_sum, pos_count


def accumulate_until_exceed_while(threshold_s: float, values: list[float]) -> tuple[int, float]:
    """Завдання 3.2 (цикл while): додає невід'ємні числа, поки сума не стане строго більшою за threshold_s."""
    if not math.isfinite(threshold_s) or threshold_s <= 0:
        raise ValueError("Поріг S має бути скінченним додатним числом (S > 0).")

    total = 0.0
    count = 0
    idx = 0

    while total <= threshold_s:
        if idx >= len(values):
            raise ValueError("Недостатньо вхідних чисел для перевищення порогу S.")
        val = values[idx]
        idx += 1
        if not math.isfinite(val) or val < 0:
            raise ValueError("Допускаються лише скінченні невід'ємні числа (>= 0).")
        total += val
        count += 1

    return count, total


def run_tests() -> None:
    """Перевірка звичайних та граничних випадків для обох циклів."""
    # Тести для циклу for
    assert sum_and_count_positive_for([5, -3, 0, 12, -1, 3]) == (20, 3)
    assert sum_and_count_positive_for([]) == (0, 0)           # граничний випадок: N = 0
    assert sum_and_count_positive_for([-7, 0, -2]) == (0, 0)    # немає додатних чисел

    # Тести для циклу while
    assert accumulate_until_exceed_while(10.0, [4.0, 3.0, 2.0, 5.0]) == (4, 14.0)
    assert accumulate_until_exceed_while(5.0, [0.0, 0.0, 6.0]) == (3, 6.0)       # нулі не збільшують суму
    assert accumulate_until_exceed_while(5.0, [8.0]) == (1, 8.0)               # граничний: перше число > S

    print("=== Усі автотести Завдання 3 пройдено успішно ===")
    print("for [5, -3, 0, 12, -1, 3] -> сума = 20, кількість = 3")
    print("for [] (N=0)              -> сума = 0, кількість = 0")
    print("while S=10, [4, 3, 2, 5]  -> кількість = 4, сума = 14.0")
    print("while S=5, [8]            -> кількість = 1, сума = 8.0\n")


def main() -> None:
    run_tests()

    # Інтерактивний запуск Завдання 3.1 (цикл for)
    try:
        n = int(input("Завдання 3.1 (for). Введіть кількість чисел N: "))
        if n < 0:
            print("Помилка: N не може бути від'ємним.")
            return
        nums = []
        for i in range(n):
            nums.append(int(input(f"  Введіть ціле число {i + 1}: ")))
        pos_sum, pos_count = sum_and_count_positive_for(nums)
        print(f"Результат (for): сума додатних = {pos_sum}, кількість додатних = {pos_count}\n")
    except ValueError as err:
        print(f"Помилка введення у Завданні 3.1: {err}")
        return

    # Інтерактивний запуск Завдання 3.2 (цикл while)
    try:
        s_val = float(input("Завдання 3.2 (while). Введіть додатне число S: ").strip().replace(",", "."))
        if not math.isfinite(s_val) or s_val <= 0:
            print("Помилка: S має бути більше 0.")
            return
        total = 0.0
        count = 0
        while total <= s_val:
            x_val = float(input("  Введіть невід'ємне число: ").strip().replace(",", "."))
            if not math.isfinite(x_val) or x_val < 0:
                print("Помилка: число має бути >= 0.")
                return
            total += x_val
            count += 1
        print(f"Результат (while): введено чисел = {count}, отримана сума = {total}")
    except ValueError as err:
        print(f"Помилка введення у Завданні 3.2: {err}")


if __name__ == "__main__":
    main()