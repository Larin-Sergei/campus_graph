
from graph import DirectedWeightedGraph

from algorithms import (
    to_edge_list,
    to_adjacency_list,
    to_adjacency_matrix,
    to_weight_matrix,
    incoming_neighbors,
    find_sources,
    find_sinks,
    check_degree_invariants,
    is_valid_walk,
    walk_weight,
    is_simple_path,
    is_cycle,
)


def test_walks(graph):
    print("\nЭТАП 5. МАРШРУТЫ, ПУТИ И ЦИКЛЫ")
    print("-" * 50)

    walks = [
        ["A", "B", "C", "D", "E", "F"],
        ["B", "C", "D", "B"],
        ["A", "D", "E"],
        ["A", "B", "C", "B"],
    ]

    for number, vertices in enumerate(walks, start=1):
        print(f"\nМаршрут {number}:")
        print(" -> ".join(vertices))

        valid = is_valid_walk(graph, vertices)

        print(
            "Допустимый маршрут:",
            yes_no(valid)
        )

        if valid:
            simple = is_simple_path(vertices)
            cycle = is_cycle(graph, vertices)

            print("Простой путь:", yes_no(simple))
            print("Цикл:", yes_no(cycle))
            print("Количество рёбер:", len(vertices) - 1)
            print("Вес маршрута:", walk_weight(
                graph, vertices
            ))

        else:
            # Находим отсутствующее ребро
            for i in range(len(vertices) - 1):
                source = vertices[i]
                target = vertices[i + 1]

                if not graph.has_edge(source, target):
                    print(
                        f"Причина: ребро "
                        f"{source} -> {target} отсутствует"
                    )

                    break

    print("\nКонтрольные проверки:")

    check(
        "Маршрут 1 является простым путём",
        is_valid_walk(graph, walks[0])
        and is_simple_path(walks[0])
        and len(walks[0]) - 1 == 5
        and walk_weight(graph, walks[0]) == 9
    )

    check(
        "Маршрут 2 является циклом",
        is_cycle(graph, walks[1])
        and len(walks[1]) - 1 == 3
        and walk_weight(graph, walks[1]) == 7
    )

    check(
        "Маршрут 3 недопустим",
        not is_valid_walk(graph, walks[2])
    )

    check(
        "Маршрут 4 недопустим",
        not is_valid_walk(graph, walks[3])
    )


def print_graph_degrees(graph):
    print("\nЭТАП 4. СТЕПЕНИ ВЕРШИН")
    print("-" * 50)

    print(
        f"{'Вершина':<10}"
        f"{'Исх. ст.':<12}"
        f"{'Вх. ст.':<12}"
        f"{'Исх. соседи':<18}"
        f"{'Вх. соседи':<18}"
    )

    for vertex in sorted(graph.vertices):
        out_degree = graph.out_degree(vertex)
        in_degree = graph.in_degree(vertex)

        outgoing = ", ".join(
            graph.neighbors(vertex)
        ) or "—"

        incoming = ", ".join(
            incoming_neighbors(graph, vertex)
        ) or "—"

        print(
            f"{vertex:<10}"
            f"{out_degree:<12}"
            f"{in_degree:<12}"
            f"{outgoing:<18}"
            f"{incoming:<18}"
        )

    total_out_degree = sum(
        graph.out_degree(vertex)
        for vertex in graph.vertices
    )

    total_in_degree = sum(
        graph.in_degree(vertex)
        for vertex in graph.vertices
    )

    print("\nПроверка инвариантов:")
    print("Сумма исходящих степеней:", total_out_degree)
    print("Сумма входящих степеней:", total_in_degree)
    print("Количество рёбер:", graph.edge_count())

    check(
        "Инварианты выполняются",
        check_degree_invariants(graph)
    )

    sources = ", ".join(find_sources(graph))
    sinks = ", ".join(find_sinks(graph))

    print("\nИсточники:", sources or "Нет")
    print("Стоки:", sinks or "Нет")


def print_matrix(matrix, vertices):
    print(" " * 5, end="")

    for vertex in vertices:
        print(f"{vertex:>5}", end="")

    print()

    for vertex, row in zip(vertices, matrix):
        print(f"{vertex:>5}", end="")

        for value in row:
            if value == float("inf"):
                value = "∞"

            print(f"{value:>5}", end="")

        print()


def print_graph_representations(graph):
    print("\nЭТАП 3. ПРЕДСТАВЛЕНИЯ ГРАФА")
    print("-" * 50)

    # 3.1. Список рёбер
    print("\n3.1. Список рёбер:")

    edges = to_edge_list(graph)

    for edge in edges:
        print(edge)

    # 3.2. Список смежности
    print("\n3.2. Список смежности:")

    adjacency_list = to_adjacency_list(graph)

    for vertex, neighbors in adjacency_list.items():
        neighbors_str = ", ".join(
            f"{neighbor}({weight})"
            for neighbor, weight in neighbors
        )

        print(f"{vertex}: {neighbors_str or '—'}")

    # 3.3. Матрица смежности
    print("\n3.3. Матрица смежности:")

    vertices = sorted(graph.vertices)

    adjacency_matrix = to_adjacency_matrix(graph)

    print_matrix(adjacency_matrix, vertices)

    # 3.4. Начальная матрица весов
    print("\n3.4. Начальная матрица весов:")

    weight_matrix = to_weight_matrix(graph)

    print_matrix(weight_matrix, vertices)


def create_graph():
    graph = DirectedWeightedGraph()

    vertices = ["A", "B", "C", "D", "E", "F", "G"]

    edges = [
        ("A", "B", 3),
        ("A", "C", 8),
        ("A", "E", 15),
        ("B", "C", 2),
        ("B", "D", 5),
        ("C", "D", 1),
        ("C", "E", 7),
        ("D", "B", 4),
        ("D", "E", 2),
        ("D", "F", 6),
        ("E", "F", 1),
        ("F", "C", 3),
        ("G", "F", 2),
    ]

    for vertex in vertices:
        graph.add_vertex(vertex)

    # Рёбра добавляются строго в заданном порядке
    for source, target, weight in edges:
        graph.add_edge(source, target, weight)

    return graph


def yes_no(value):
    return "Да" if value else "Нет"


def print_graph_properties(graph):
    print("\nЭТАП 1. ОСНОВНЫЕ ПОНЯТИЯ ГРАФОВ")
    print("-" * 50)

    print("Количество вершин:", graph.vertex_count())
    print("Количество рёбер:", graph.edge_count())

    print("Ориентированный: Да")
    print("Взвешенный: Да")

    print("Имеет петли:",
          yes_no(graph.has_loops()))

    print("Имеет кратные рёбра:",
          yes_no(graph.has_multiple_edges()))

    print("Простой:",
          yes_no(not graph.has_loops()
                 and not graph.has_multiple_edges()))

    print("Имеет циклы:",
          yes_no(graph.has_cycles()))

    print("Слабосвязный:",
          yes_no(graph.is_weakly_connected()))

    print("Сильносвязный:",
          yes_no(graph.is_strongly_connected()))


def check(description, condition):
    status = "OK" if condition else "ОШИБКА"
    print(f"[{status}] {description}")


def test_graph_operations(graph):
    print("\nЭТАП 2. ПРОВЕРКА ОПЕРАЦИЙ ГРАФА")
    print("-" * 50)

    # Проверка 1
    check(
        "1. Добавлены вершины A-G",
        graph.vertex_count() == 7
    )

    # Проверка 2
    check(
        "2. Добавлены 13 исходных рёбер",
        graph.edge_count() == 13
    )

    # Проверка 3
    result = graph.add_edge("A", "B", 3)

    check(
        "3. Повторное ребро A -> B отклонено",
        not result
    )

    # Проверка 4
    result = graph.add_edge("A", "A", 5)

    check(
        "4. Петля A -> A отклонена",
        not result
    )

    # Проверка 5
    result = graph.add_edge("X", "A", 5)

    check(
        "5. Ребро из вершины X отклонено",
        not result
    )

    # Проверка 6
    result = graph.remove_edge("A", "E")

    check(
        "6. Ребро A -> E удалено",
        result and not graph.has_edge("A", "E")
    )

    # Проверка 7
    check(
        "7. Количество рёбер равно 12",
        graph.edge_count() == 12
    )

    # Проверка 8
    result = graph.add_edge("A", "E", 15)

    check(
        "8. Ребро A -> E восстановлено с весом 15",
        result and graph.get_weight("A", "E") == 15
    )

    # Проверка 9
    check(
        "9. Количество рёбер снова равно 13",
        graph.edge_count() == 13
    )


def main():
    graph = create_graph()

    # Этап 1
    print_graph_properties(graph)

    # Этап 2
    test_graph_operations(graph)

    # Этап 3
    print_graph_representations(graph)

    # Этап 4
    print_graph_degrees(graph)

    # Этап 5
    test_walks(graph)


if __name__ == "__main__":
    main()
