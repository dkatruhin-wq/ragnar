```python
phone_book = {
    "Анна": "+79991112233",
    "Борис": "+79994445566",
    "Виктор": "+79997778899"
}

while True:
    print("\n1 - показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    choice = input("Выберите действие: ")

    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")
    elif choice == "2":
        name = input("Введите имя: ")
        if name in phone_book:
            print("Контакт с подобным именем уже есть")
        else:
            phone = input("Введите телефон: ")
            phone_book[name] = phone
    elif choice == "3":
        name = input("Введите имя для удаления: ")
        if name in phone_book:
            del phone_book[name]
        else:
            print("Такого контакта не существует")
    elif choice == "4":
        exit()
    else:
        print("Неизвестная команда")
```
