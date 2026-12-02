
# Этап 3. Представления графа

def to_edge_list(graph):
    edges = []

    for source in sorted(graph.vertices):
        for target in graph.neighbors(source):
            weight = graph.get_weight(source, target)

            edges.append((source, target, weight))

    return edges


def to_adjacency_list(graph):
    adjacency_list = {}

    for vertex in sorted(graph.vertices):
        adjacency_list[vertex] = []

        for neighbor in graph.neighbors(vertex):
            weight = graph.get_weight(vertex, neighbor)

            adjacency_list[vertex].append(
                (neighbor, weight)
            )

    return adjacency_list


def to_adjacency_matrix(graph):
    vertices = sorted(graph.vertices)
    size = len(vertices)

    matrix = [
        [0 for _ in range(size)]
        for _ in range(size)
    ]

    for i, source in enumerate(vertices):
        for j, target in enumerate(vertices):
            if graph.has_edge(source, target):
                matrix[i][j] = 1

    return matrix


def to_weight_matrix(graph):
    vertices = sorted(graph.vertices)
    size = len(vertices)

    matrix = [
        [float("inf") for _ in range(size)]
        for _ in range(size)
    ]

    for i, source in enumerate(vertices):
        for j, target in enumerate(vertices):
            if i == j:
                matrix[i][j] = 0

            elif graph.has_edge(source, target):
                matrix[i][j] = graph.get_weight(
                    source, target
                )

    return matrix


# Этап 4. Степени вершин и характеристики графа

def incoming_neighbors(graph, vertex):
    neighbors = []

    for source in sorted(graph.vertices):
        if graph.has_edge(source, vertex):
            neighbors.append(source)

    return neighbors


def find_sources(graph):
    sources = []

    for vertex in sorted(graph.vertices):
        if graph.in_degree(vertex) == 0:
            sources.append(vertex)

    return sources


def find_sinks(graph):
    sinks = []

    for vertex in sorted(graph.vertices):
        if graph.out_degree(vertex) == 0:
            sinks.append(vertex)

    return sinks


def check_degree_invariants(graph):
    total_out_degree = sum(
        graph.out_degree(vertex)
        for vertex in graph.vertices
    )

    total_in_degree = sum(
        graph.in_degree(vertex)
        for vertex in graph.vertices
    )

    edge_count = graph.edge_count()

    return (
        total_out_degree == edge_count
        and total_in_degree == edge_count
    )


# Этап 5. Маршруты, пути и циклы

def is_valid_walk(graph, vertices):
    if not vertices:
        return False

    # Проверяем существование всех вершин
    for vertex in vertices:
        if vertex not in graph.adjacency:
            return False

    # Проверяем существование всех рёбер
    for i in range(len(vertices) - 1):
        source = vertices[i]
        target = vertices[i + 1]

        if not graph.has_edge(source, target):
            return False

    return True


def walk_weight(graph, vertices):
    if not is_valid_walk(graph, vertices):
        return None

    total_weight = 0

    for i in range(len(vertices) - 1):
        source = vertices[i]
        target = vertices[i + 1]

        total_weight += graph.get_weight(
            source, target
        )

    return total_weight


def is_simple_path(vertices):
    return (
        len(vertices) > 0
        and len(vertices) == len(set(vertices))
    )


def is_cycle(graph, vertices):
    if len(vertices) < 3:
        return False

    if not is_valid_walk(graph, vertices):
        return False

    if vertices[0] != vertices[-1]:
        return False

    # Все вершины, кроме повторяющейся
    # конечной вершины, должны быть уникальными
    return (
        len(vertices[:-1])
        == len(set(vertices[:-1]))
    )
