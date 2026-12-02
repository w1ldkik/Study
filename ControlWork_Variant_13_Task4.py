# Завдання 4. Варіант 13. Колекції та обробка даних (матриця, рядок/список, кортеж)

# Набори літер українського алфавіту у нижньому регістрі
UKR_VOWELS = ("а", "е", "є", "и", "і", "ї", "о", "у", "ю", "я")
UKR_CONSONANTS = (
    "б", "в", "г", "ґ", "д", "ж", "з", "й", "к", "л", "м",
    "н", "п", "р", "с", "т", "ф", "х", "ц", "ч", "ш", "щ"
)


# -------------------- Завдання 4.1: Двовимірний масив --------------------
def analyze_matrix_rows(matrix: list[list[int | float]]) -> tuple[list[float], list[int], float | None]:
    """Обчислює середнє арифметичне кожного рядка та номери рядків із найбільшим середнім."""
    if not matrix:
        return [], [], None

    row_averages = []
    for row in matrix:
        if len(row) == 0:
            raise ValueError("Рядок матриці не може бути порожнім.")
        row_sum = 0
        for val in row:
            row_sum += val
        row_averages.append(row_sum / len(row))

    max_avg = row_averages[0]
    for avg in row_averages[1:]:
        if avg > max_avg:
            max_avg = avg

    best_row_numbers = [
        idx + 1 for idx, avg in enumerate(row_averages) if abs(avg - max_avg) < 1e-12
    ]
    return row_averages, best_row_numbers, max_avg


# -------------------- Завдання 4.2: Рядок українською мовою --------------------
def count_ukr_string_elements(text: str) -> dict[str, int]:
    """Підраховує українські голосні, приголосні, цифри та пробіли у рядку."""
    stats = {
        "vowels": 0,
        "consonants": 0,
        "digits": 0,
        "spaces": 0,
    }

    # Перетворюємо символи рядка у список для посимвольного опрацювання
    chars = list(text)
    for ch in chars:
        low = ch.lower()
        if low in UKR_VOWELS:
            stats["vowels"] += 1
        elif low in UKR_CONSONANTS:
            stats["consonants"] += 1
        elif ch.isdigit():
            stats["digits"] += 1
        elif ch == " ":
            stats["spaces"] += 1
        # Інші символи (ь, апостроф, знаки пунктуації тощо) ігноруються

    return stats


# -------------------- Завдання 4.3: Кортеж цілих чисел --------------------
def is_non_decreasing_tuple(data: tuple[int, ...]) -> bool:
    """Перевіряє, чи утворюють елементи кортежу неспадальну послідовність."""
    for i in range(1, len(data)):
        if data[i] < data[i - 1]:
            return False
    return True


def main() -> None:
    print("=== 4.1. Обробка двовимірного масиву (матриці) ===")
    matrix_1 = [
        [4, 8, 6],      # середнє = 6.0
        [10, 14, 12],   # середнє = 12.0 (максимум)
        [3, 9, 6],      # середнє = 6.0
        [15, 9, 12],    # середнє = 12.0 (максимум)
    ]
    avgs, best_rows, max_avg = analyze_matrix_rows(matrix_1)
    for idx, (row, avg) in enumerate(zip(matrix_1, avgs), start=1):
        print(f"  Рядок {idx}: {row} -> середнє арифметичне = {avg:.2f}")
    print(f"  Найбільше середнє значення: {max_avg:.2f} (рядки № {best_rows})\n")

    print("=== 4.2. Підрахунок символів у рядку українською мовою ===")
    sample_text = "Київ – 2026: сім днів тижня!"
    res_stats = count_ukr_string_elements(sample_text)
    print(f"  Вхідний рядок: \"{sample_text}\"")
    print(f"  Голосних: {res_stats['vowels']}, приголосних: {res_stats['consonants']}, "
          f"цифр: {res_stats['digits']}, пробілів: {res_stats['spaces']}\n")

    print("=== 4.3. Перевірка кортежу на неспадальну послідовність ===")
    test_tuples = [
        (1, 3, 3, 7, 12),   # неспадна (допускає рівні сусідні елементи)
        (5, 8, 6, 10),      # порушення порядку (6 < 8)
        (-4, -4, 0, 2),     # неспадна з від'ємними числами
        (42,),              # граничний випадок: 1 елемент
        (),                 # граничний випадок: порожній кортеж
    ]
    for tpl in test_tuples:
        print(f"  Кортеж {tpl} -> неспадна послідовність: {is_non_decreasing_tuple(tpl)}")


if __name__ == "__main__":
    main()