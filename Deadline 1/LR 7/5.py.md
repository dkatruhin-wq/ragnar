```python
import math

a, op, b = input("Введите выражение (число1 знак число2): ").split()
a, b = float(a), float(b)

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b if b != 0 else "Деление на ноль")
elif op == "%":
    print(a % b)
elif op == "//":
    print(a // b)
elif op == "**":
    print(a ** b)
elif op == "%%":
    print(a * (b / 100))
elif op == "/**":
    print(math.sqrt(a) if b == 2 else a ** (1 / b))
else:
    print("Неизвестный знак")
```

