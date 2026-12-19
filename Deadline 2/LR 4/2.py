```python
numbers = [12, 55, 8, 91, 44, 67, 23, 78, 30, 100]

even_numbers = [x for x in numbers if x % 2 == 0]
greater_than_50 = [x for x in numbers if x > 50]

print(f"Исходный список: {numbers}")
print(f"Чётные числа: {even_numbers}")
print(f"Числа больше 50: {greater_than_50}")
```
