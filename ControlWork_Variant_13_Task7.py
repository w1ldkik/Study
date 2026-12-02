# Завдання 7. Варіант 13. Читання, обробка та запис текстових файлів у Python
from pathlib import Path


def number_file_lines(input_path: Path, output_path: Path) -> int:
    """Зчитує рядки з input_path (UTF-8) та записує у output_path (UTF-8) з порядковими номерами."""
    if not input_path.exists():
        raise FileNotFoundError(f"Вхідний файл '{input_path}' не знайдено у робочій папці.")
    if not input_path.is_file():
        raise OSError(f"Шлях '{input_path}' не є звичайним файлом.")

    # Читання вмісту вхідного файлу в кодуванні UTF-8
    with open(input_path, mode="r", encoding="utf-8") as infile:
        raw_lines = infile.readlines()

    # Формування пронумерованих рядків (нумерація з 1)
    numbered_lines = []
    for line_number, raw_line in enumerate(raw_lines, start=1):
        clean_line = raw_line.rstrip("\r\n")
        numbered_lines.append(f"{line_number}: {clean_line}\n")

    # Запис результату у вихідний файл в кодуванні UTF-8
    with open(output_path, mode="w", encoding="utf-8") as outfile:
        outfile.writelines(numbered_lines)

    return len(numbered_lines)


def run_tests(work_dir: Path) -> None:
    """Перевірка роботи на багаторядковому файлі, однорядковому, порожньому та відсутньому файлі."""
    test_dir = work_dir / "_task7_test_tmp"
    test_dir.mkdir(exist_ok=True)

    # 1. Багаторядковий файл (приклад з умови)
    in_multi = test_dir / "input_multi.txt"
    out_multi = test_dir / "output_multi.txt"
    in_multi.write_text("Перший рядок\nДругий рядок\nТретій рядок\n", encoding="utf-8")
    cnt_multi = number_file_lines(in_multi, out_multi)
    assert cnt_multi == 3
    assert out_multi.read_text(encoding="utf-8") == "1: Перший рядок\n2: Другий рядок\n3: Третій рядок\n"

    # 2. Граничний випадок: порожній файл
    in_empty = test_dir / "input_empty.txt"
    out_empty = test_dir / "output_empty.txt"
    in_empty.write_text("", encoding="utf-8")
    cnt_empty = number_file_lines(in_empty, out_empty)
    assert cnt_empty == 0
    assert out_empty.read_text(encoding="utf-8") == ""

    # 3. Граничний випадок: один рядок без переносу в кінці
    in_single = test_dir / "input_single.txt"
    out_single = test_dir / "output_single.txt"
    in_single.write_text("Єдиний тестовий рядок", encoding="utf-8")
    cnt_single = number_file_lines(in_single, out_single)
    assert cnt_single == 1
    assert out_single.read_text(encoding="utf-8") == "1: Єдиний тестовий рядок\n"

    # 4. Перевірка відсутності файлу
    missing_file = test_dir / "no_such_file.txt"
    try:
        number_file_lines(missing_file, test_dir / "out_missing.txt")
        assert False, "Очікувався виняток FileNotFoundError"
    except FileNotFoundError as err:
        print(f"  Перевірка відсутнього файлу: коректно оброблено ({err})")

    # Прибирання тимчасових тестових файлів
    for f in test_dir.iterdir():
        f.unlink()
    test_dir.rmdir()
    print("  Автотести Завдання 7 (багаторядковий, порожній, однорядковий, відсутній файл) успішні.\n")


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    input_file = base_dir / "input.txt"
    output_file = base_dir / "output.txt"

    run_tests(base_dir)

    try:
        processed_count = number_file_lines(input_file, output_file)
        if processed_count == 0:
            print(f"Файл '{input_file.name}' порожній. Створено порожній файл '{output_file.name}'.")
        else:
            print(f"Успішно оброблено рядків: {processed_count}. Результат записано у '{output_file.name}'.")
    except (FileNotFoundError, OSError) as err:
        print(f"Помилка роботи з файлом: {err}")


if __name__ == "__main__":
    main()