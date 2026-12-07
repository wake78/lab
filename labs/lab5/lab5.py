
import csv
import re


def solve_task1(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    capitalized_words = re.findall(
        r"\b[А-ЯЁA-Z][А-ЯЁа-яёA-Za-z]*\b", text
    )
    words_before_colon = re.findall(
        r"\b[А-ЯЁа-яёA-Za-z]+(?=:)", text
    )

    print("Задание 1")
    print("Слова с большой буквы:", capitalized_words)
    print("Слова перед двоеточием:", words_before_colon)


def solve_task2(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    closing_tags = re.findall(r"</[A-Za-z][A-Za-z0-9-]*\s*>", text)
    unique_tags = list(dict.fromkeys(closing_tags))

    print("\nЗадание 2")
    print(unique_tags)


def solve_task3(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as file:
        text = file.read()

    ids = re.findall(r"(?<!\S)\d+(?!\S)", text)
    surnames = re.findall(r"(?<!\S)[A-Z][a-z]+(?!\S)", text)
    emails = re.findall(r"[\w.%+-]+@[\w.-]+\.[A-Za-z]+", text)
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
    websites = re.findall(r"https?://\S+", text)

    if not (
        len(ids) == len(surnames) == len(emails)
        == len(dates) == len(websites)
    ):
        raise ValueError("Количество элементов не совпадает")

    with open(output_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Surname", "Email", "Date", "Website"])

        for i in range(len(ids)):
            writer.writerow([
                ids[i],
                surnames[i],
                emails[i],
                dates[i],
                websites[i],
            ])

    print("\nЗадание 3")
    print("Количество записей:", len(ids))


def solve_task_add(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    dates = re.findall(
        r"(?<!\d)(?:\d{2}[-/.]\d{2}[-/.]\d{4}|"
        r"\d{4}[-/.]\d{2}[-/.]\d{2})(?!\d)", text
    )

    phones = re.findall(r"\+\d[\d()-]{8,20}\d", text)

    files = re.findall(
        r"[A-Za-z0-9_#-]+(?:\([A-Za-z0-9_]+\))?"
        r"\.(?:pdf|mp3|7z|h|jpeg)(?![A-Za-z0-9])", text
    )

    print("\nДополнительное задание")
    print("Даты:", dates)
    print("Телефоны:", phones)
    print("Файлы:", files)
    print("Всего найдено:", len(dates) + len(phones) + len(files))


if __name__ == "__main__":
    task1_file = "C:\\pythonprojects\\labs\\lab5\\task1-ru.txt"
    task2_file = "C:\\pythonprojects\\labs\\lab5\\task2.html"
    task3_file = "C:\\pythonprojects\\labs\\lab5\\task3.txt"
    task_add_file = "C:\\pythonprojects\\labs\\lab5\\task_add.txt"
    output_file = "result_task3.csv"

    solve_task1(task1_file)
    solve_task2(task2_file)
    solve_task3(task3_file, output_file)
    solve_task_add(task_add_file)
