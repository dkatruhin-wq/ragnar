```python
password = input("Придумайте пароль: ")
confirm = input("Подтвердите пароль: ")

if password == confirm:
    login = input("Введите пароль для входа: ")
    if login == password:
        print("Access")
    else:
        print("Denied")
else:
    print("Пароли не совпадают")
```
