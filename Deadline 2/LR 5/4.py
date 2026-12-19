```python
text = input("Введите текст: ")

words = set(text.lower().split())
long_words = {word for word in words if len(word) > 5}
has_keywords = "python" in words or "programming" in words

print(f"\nУникальные слова: {len(words)}")
print(f"Длинные слова: {long_words}")
print(f"Найдены ключевые слова: {has_keywords}")
```
