def total_salary(path):
    total_salary_sum = 0
    developers_count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue
                try:
                    _, salary = line.split(",")
                    total_salary_sum += int(salary)
                    developers_count += 1
                except ValueError:
                    print(f"Некоректний формат: {line}")

        average_salary = total_salary_sum / developers_count if developers_count > 0 else 0
        return total_salary_sum, average_salary

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return 0, 0
    except OSError as error:
        print(f"Помилка читання файлу: {error}")
        return 0, 0

if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average:.0f}")