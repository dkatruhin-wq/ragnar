```mermaid
flowchart TD
    Start([Начало]) --> InputN[/Ввод размера массива N/]
    InputN --> InputArr[/Ввод элементов массива A/]
    InputArr --> InitMax["max = A[0], i = 1"]
    InitMax --> LoopCond{i < N?}
    LoopCond -- Нет --> Output[/Вывод max/]
    Output --> End([Конец])
    LoopCond -- Да --> CheckMax{"A[i] > max?"}
    CheckMax -- Да --> UpdateMax["max = A[i]"]
    CheckMax -- Нет --> Inc[i = i + 1]
    UpdateMax --> Inc
    Inc --> LoopCond
```
