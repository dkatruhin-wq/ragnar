
```python
n = int(input("Ввод: "))
total_sum = 0
numbers = []
for i in range(1, n + 1):
    total_sum += i
    numbers.append(str(i))
print(f"Вывод: {total_sum} ({' + '.join(numbers)})")
```
