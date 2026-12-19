```mermaid
flowchart TD
    Start([Начало]) --> Input[/Ввод графа G, начальной вершины S и конечной E/]
    Input --> Init["dist[S] = 0, для остальных = ∞<br/>visited = пустое множество"]
    Init --> MainLoop{Есть непосещённые вершины<br/>с dist < ∞?}
    MainLoop -- Нет --> Output[/Вывод кратчайшего пути до E/]
    Output --> End([Конец])
    MainLoop -- Да --> PickMin[current = непосещённая вершина<br/>с минимальным dist]
    PickMin --> CheckEnd{current == E?}
    CheckEnd -- Да --> Output
    CheckEnd -- Нет --> MarkVisited[Добавить current в visited]
    MarkVisited --> EdgeLoop{Есть необработанные соседи v<br/>у вершины current?}
    EdgeLoop -- Нет --> MainLoop
    EdgeLoop -- Да --> CalcDist["newDist = dist[current] + вес(current, v)"]
    CalcDist --> RelaxCond{"v не в visited И<br/>newDist < dist[v]?"}
    RelaxCond -- Да --> UpdateDist["dist[v] = newDist"]
    RelaxCond -- Нет --> EdgeLoop
    UpdateDist --> EdgeLoop
```
