```python
import string
from collections import Counter

print("Введите текст (для завершения ввода нажмите Enter на пустой строке):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines).lower()
clean_text = text.translate(str.maketrans("", "", string.punctuation))
words = clean_text.split()

if words:
    longest = max(words, key=len)
    shortest = min(words, key=len)
    avg_len = sum(len(w) for w in words) / len(words)
    top_5 = Counter(words).most_common(5)

    print(f"Самое длинное слово: {longest}")
    print(f"Самое короткое слово: {shortest}")
    print(f"Средняя длина: {avg_len:.1f}")
    print(f"Топ-5 слов: {top_5}")
```
