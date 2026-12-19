```python
def calc_avg(numbers: list[float]) -> float:
    """
    Вычисляет среднее арифметическое элементов списка.

    Args:
        numbers: Список чисел.

    Returns:
        Среднее значение элементов списка (или 0.0, если список пуст).
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

print(calc_avg([10, 20, 30, 40]))


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """
    Объединяет части ФИО в единую строку с опциональным форматированием регистра.

    Args:
        parts: Список строк с частями ФИО.
        capitalize: Флаг, определяющий, нужно ли начинать каждое слово с заглавной буквы.

    Returns:
        Отформатированная строка ФИО.
    """
    fio = " ".join(parts)
    if capitalize:
        return fio.title()
    return fio

print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))


def filter_scores(data_dict: dict[str, int], min_value: int) -> dict[str, int]:
    """
    Фильтрует словарь оценок, оставляя записи со значением не ниже заданного порога.

    Args:
        data_dict: Словарь, где ключ — название предмета, а значение — оценка.
        min_value: Минимальное пороговое значение оценки.

    Returns:
        Новый словарь с отфильтрованными записями.
    """
    result = {}
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
    return result

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
```
