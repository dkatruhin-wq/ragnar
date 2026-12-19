```python
text = input("Введите текст: ")
word = input("Введите слово: ")

if word in text:
    print(f"Слово есть в тексте. Количество вхождений: {text.count(word)}")
else:
    print("Слова нет в тексте")
```
