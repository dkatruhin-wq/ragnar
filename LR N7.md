---
name: Основы функций. 2
tags:
  - practic
  - "#python"
---
## Основы функций. 2.

**Цель работы:** Изучить, как пользоваться функциями

**Задачи работы:**
1. Изучить теоретический материал
2. Составить алгоритмы по заданию

**Критерии оценки:**
1. Правильность выполнения задания

**Формат предоставления работы:**
На своём github репозитории разместить папку `deadline_2/LR_7` и в неё сохранить ==.py== файлы заданий (1 файл на одно задание - 1.py, 2.py, 3.py и тд.).

### Теоретическая часть
[[Основы Функций]]

### Практическая часть

#### Задание 1
Напишите функцию `sum_numbers`, которая принимает произвольное количество числовых аргументов и возвращает их сумму. ==Добавьте к функции аннотации типов и строку документации (docstring)==.

**Пример:**
Вызов функции: 
```python
print(sum_numbers(1, 2, 3, 4, 5))
```

Вывод:
```text
15
```

*Примечание: Для решения используйте `*args`.*

```python
def sum_numbers(*args: float) -> float:
    """
    Вычисляет сумму произвольного количества числовых аргументов.

    Args:
        *args: Произвольное количество чисел (int или float).

    Returns:
        Сумма переданных чисел.
    """
    return sum(args)

print(sum_numbers(1, 2, 3, 4, 5))
```

#### Задание 2
Создайте функцию `build_user_profile`, которая принимает обязательный аргумент `user_id` и произвольное количество именованных аргументов с дополнительной информацией о пользователе (например, `name="Иван"`, `city="Томск"`). ==Функция должна возвращать словарь, в котором `user_id` и вся дополнительная информация объединены.==

**Пример:**
Вызов функции:
```python
profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")

print(profile)
```

Вывод:
```text
{'user_id': 101, 'name': 'Анна', 'status': 'online', 'email': 'anna@example.com'}
```

*Примечание: Используйте `**kwargs` для сбора именованных аргументов.*

```python
def build_user_profile(user_id: int, **kwargs) -> dict:
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile

profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)
```

#### Задание 3
Ваша задача — проанализировать код трёх функций, приведённых ниже. 

Определите, что делает каждая из них, какие типы данных она принимает и какой тип данных возвращает. 

Затем добавьте к каждой функции:
1. Полную строку документации (docstring) в стандартном формате (описание, Args, Returns).
2. Аннотации типов для всех аргументов и для возвращаемого значения.
3. Объедините все три функции в один файл 3.py с их примерами использования и с проделанными пунктами 1-2

##### Функция 1
```python
def calc_avg(numbers):
    if not numbers:
        return 0.0
        
    return sum(numbers) / len(numbers)

# Пример выполнения
print(calc_avg([10, 20, 30, 40]))
```

##### Функция 2
```python 
def fmt_fio(parts, capitalize=True):
    fio = " ".join(parts)
    
    if capitalize:
        return fio.title()
        
    return fio

# Пример выполнения
print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))
```

##### Функция 3
```python
def filter_scores(data_dict, min_value):
    result = {}
    
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
            
    return result

# Пример выполнения
scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
```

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

#### Задание 4
Создайте глобальную переменную `call_counter`, равную 0. Напишите функцию `increment_counter`, которая при каждом вызове увеличивает эту переменную на 1. ==Функция не должна ничего возвращать==.

**Пример:**
Вызов функции:
```python
increment_counter()
increment_counter()
increment_counter()
print(call_counter)

```

Вывод:
```text
3
```

*Примечание: Используйте ключевое слово `global` для изменения переменной.*

```python
call_counter = 0

def increment_counter() -> None:
    global call_counter
    call_counter += 1

increment_counter()
increment_counter()
increment_counter()
print(call_counter)
```

#### Задание 5
Напишите функцию `format_report`, которая принимает один обязательный аргумент `report_title` (название отчета), произвольное количество позиционных аргументов `*data` (пункты отчета) и произвольное количество именованных аргументов `**properties` (метаданные, например, `author="Петров"`). ==Функция должна выводить отформатированный отчет.==

**Пример:**
Вызов функции:
```python
format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)
```

Вывод:
```text
--- Отчет: Ежедневный отчет ---
Данные:
 - Продажи выросли на 10%
 - Новых клиентов: 5

Свойства:
 - author: Сидоров А.В.
 - date: 2025-11-04
------------------------------
```

```python
def format_report(report_title: str, *data: str, **properties) -> None:
    print(f"--- Отчет: {report_title} ---")
    print("Данные:")
    for item in data:
        print(f" - {item}")
    print("\nСвойства:")
    for key, value in properties.items():
        print(f" - {key}: {value}")

format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)
```

#### Задание 6* (+1 доп балл)
Напишите функцию `find_common_elements`, которая принимает два списка и возвращает новый список, содержащий только общие элементы для обоих списков, без дубликатов. ==Напишите для этой функции полную документацию (docstring) и добавьте аннотации типов==.

**Пример:**
Вызов функции:
```python
list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)
```

Вывод:
```text
[4, 5]
```

*Примечание: Порядок элементов в результирующем списке не имеет значения.*