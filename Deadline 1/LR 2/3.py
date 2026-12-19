```mermaid
flowchart TD
    Start([Начало]) --> Init[attempts = 3]
    Init --> CheckAttempts{attempts > 0?}
    CheckAttempts -- Нет --> Blocked[/Вывод: Доступ заблокирован/]
    Blocked --> End([Конец])
    CheckAttempts -- Да --> Input[/Ввод логина и пароля/]
    Input --> Verify{Логин и пароль совпадают<br/>с эталонными?}
    Verify -- Да --> Success[/Вывод: Вход выполнен успешно/]
    Success --> End
    Verify -- Нет --> Dec[attempts = attempts - 1]
    Dec --> Wrong[/Вывод: Неверный пароль/]
    Wrong --> CheckAttempts
```
