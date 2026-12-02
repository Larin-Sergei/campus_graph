
class DirectedWeightedGraph:
    def __init__(self):
        self.vertices = []
        self.adjacency = {}

    # Добавление вершины
    def add_vertex(self, vertex):
        if vertex in self.adjacency:
            return False

        self.vertices.append(vertex)
        self.adjacency[vertex] = {}
        return True

    # Добавление ориентированного ребра
    def add_edge(self, source, target, weight):
        if source not in self.adjacency:
            return False

        if target not in self.adjacency:
            return False

        if source == target:
            return False

        if self.has_edge(source, target):
            return False

        if type(weight) not in (int, float):
            return False

        if not 0 < weight < float("inf"):
            return False

        self.adjacency[source][target] = weight
        return True

    # Удаление ребра
    def remove_edge(self, source, target):
        if not self.has_edge(source, target):
            return False

        del self.adjacency[source][target]
        return True

    # Удаление вершины
    def remove_vertex(self, vertex):
        if vertex not in self.adjacency:
            return False

        del self.adjacency[vertex]
        self.vertices.remove(vertex)

        for source in self.vertices:
            if vertex in self.adjacency[source]:
                del self.adjacency[source][vertex]

        return True

    # Проверка существования ребра
    def has_edge(self, source, target):
        return (
            source in self.adjacency
            and target in self.adjacency[source]
        )

    # Получение веса ребра
    def get_weight(self, source, target):
        if self.has_edge(source, target):
            return self.adjacency[source][target]

        return None

    # Получение соседей в алфавитном порядке
    def neighbors(self, vertex):
        if vertex not in self.adjacency:
            return []

        return sorted(self.adjacency[vertex])

    # Входящая степень вершины
    def in_degree(self, vertex):
        if vertex not in self.adjacency:
            return 0

        degree = 0

        for source in self.vertices:
            if self.has_edge(source, vertex):
                degree += 1

        return degree

    # Исходящая степень вершины
    def out_degree(self, vertex):
        if vertex not in self.adjacency:
            return 0

        return len(self.adjacency[vertex])

    # Количество вершин
    def vertex_count(self):
        return len(self.vertices)

    # Количество рёбер
    def edge_count(self):
        return sum(
            len(self.adjacency[vertex])
            for vertex in self.vertices
        )

    # Проверка наличия петель
    def has_loops(self):
        return any(
            self.has_edge(vertex, vertex)
            for vertex in self.vertices
        )

    # Проверка наличия кратных рёбер
    def has_multiple_edges(self):
        for vertex in self.vertices:
            targets = list(self.adjacency[vertex])

            if len(targets) != len(set(targets)):
                return True

        return False

    # Проверка наличия циклов
    def has_cycles(self):
        # 0 — вершина не посещена
        # 1 — вершина обрабатывается
        # 2 — вершина полностью обработана
        colors = {
            vertex: 0 for vertex in self.vertices
        }

        def dfs(vertex):
            colors[vertex] = 1

            for neighbor in self.neighbors(vertex):
                if colors[neighbor] == 1:
                    return True

                if colors[neighbor] == 0:
                    if dfs(neighbor):
                        return True

            colors[vertex] = 2
            return False

        for vertex in sorted(self.vertices):
            if colors[vertex] == 0:
                if dfs(vertex):
                    return True

        return False

    # Вспомогательный обход графа
    def _dfs_visit(self, vertex, adjacency, visited):
        visited.add(vertex)

        for neighbor in sorted(adjacency[vertex]):
            if neighbor not in visited:
                self._dfs_visit(
                    neighbor, adjacency, visited
                )

    # Проверка слабой связности
    def is_weakly_connected(self):
        if not self.vertices:
            return False

        undirected = {
            vertex: set()
            for vertex in self.vertices
        }

        # Игнорируем направление рёбер
        for source in self.vertices:
            for target in self.adjacency[source]:
                undirected[source].add(target)
                undirected[target].add(source)

        visited = set()

        self._dfs_visit(
            self.vertices[0], undirected, visited
        )

        return len(visited) == self.vertex_count()

    # Проверка сильной связности
    def is_strongly_connected(self):
        if not self.vertices:
            return False

        start = self.vertices[0]
        visited = set()

        # Обход исходного графа
        self._dfs_visit(
            start, self.adjacency, visited
        )

        if len(visited) != self.vertex_count():
            return False

        # Создание транспонированного графа
        reversed_adjacency = {
            vertex: set()
            for vertex in self.vertices
        }

        for source in self.vertices:
            for target in self.adjacency[source]:
                reversed_adjacency[target].add(source)

        visited = set()

        # Обход графа с обратными рёбрами
        self._dfs_visit(
            start, reversed_adjacency, visited
        )

        return len(visited) == self.vertex_count()
