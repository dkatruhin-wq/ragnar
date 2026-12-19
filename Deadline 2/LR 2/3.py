```python
text = input("Ввод: ")
letters = digits = punctuation = spaces = 0
for c in text:
    if c.isalpha(): letters += 1
    elif c.isdigit(): digits += 1
    elif c.isspace(): spaces += 1
    elif c in ".,!?;:": punctuation += 1
print(f"Вывод:\nбукв = {letters}\nцифр = {digits}\nзнаков препинания = {punctuation}\nпробелов = {spaces}")
```
