```python
count = int(input("Сколько чисел вы хотите ввести? "))
nums = []
for i in range(1, count + 1):
    nums.append(float(input(f"Введите число {i}: ")))
mx = max(nums)
mn = min(nums)
avg = sum(nums) / count
above_avg = 0
for x in nums:
    if x > avg: above_avg += 1
print("\nРезультаты:")
print(f"Максимальное: {int(mx) if mx.is_integer() else mx}")
print(f"Минимальное: {int(mn) if mn.is_integer() else mn}")
print(f"Среднее: {avg}")
print(f"Чисел больше среднего: {above_avg}")
```
