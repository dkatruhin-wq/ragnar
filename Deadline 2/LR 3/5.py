```python
import string

word_stats = {}

while True:
    line = input()
    if line == "":
        break
    
    clean_line = line.lower().translate(str.maketrans("", "", string.punctuation))
    for word in clean_line.split():
        word_stats[word] = word_stats.get(word, 0) + 1

print(f"Статистика слов: {word_stats}")
```
