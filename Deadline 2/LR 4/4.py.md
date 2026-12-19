```python
temps = [16, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_t = max(temps)
min_t = min(temps)
avg_t = sum(temps) / len(temps)
above_avg = sum(1 for t in temps if t > avg_t)
sorted_temps = sorted(temps)
fahrenheit_temps = [round(c * 9 / 5 + 32, 1) for c in temps]

print(f"Температуры: {temps}")
print(f"Максимальная: {max_t}°C")
print(f"Минимальная: {min_t}°C")
print(f"Средняя: {avg_t:.1f}°C")
print(f"Дней выше средней: {above_avg}")
print(f"Отсортированные: {sorted_temps}")
print(f"В Фаренгейтах: {fahrenheit_temps}")
```
