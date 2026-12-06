from math import sqrt


Graph = dict[str, set[str]]
Grid = list[list[str]]
Coordinates = tuple[int, int]


INPUT_FILE = 'input'
ANCHORS = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}
SPECIAL_VALUE = '2026'


def construct_rest_of_row(graph: Graph, grid: Grid, placed_vertices: set[str], row: int) -> None:
    vertex = grid[row][0]

    for column in range(1, len(grid[row])):
        west_connections = graph[vertex]

        if row == 0:
            relevant_connections = sorted(
                [ v for v in west_connections if v not in placed_vertices ],
                key=lambda v: len(graph[v])
            )
        else:
            north_connections = graph[grid[row - 1][column]]
            relevant_connections = [
                v for v in west_connections.intersection(north_connections) if v not in placed_vertices
            ]

        vertex = relevant_connections[0]
        grid[row][column] = vertex
        placed_vertices.add(vertex)

    return


def find_corner(graph: Graph) -> str:
    for corner_candidate in graph:
        if len(graph[corner_candidate]) == 2:
            return corner_candidate

    assert False


def construct_square_grid(graph: Graph) -> Grid:
    square_side = int(sqrt(len(graph)))

    grid = [['' for _ in range(square_side)] for _ in range(square_side)]
    placed_vertices: set[str] = set()

    corner = find_corner(graph)
    grid[0][0] = corner
    placed_vertices.add(corner)
    construct_rest_of_row(graph, grid, placed_vertices, 0)

    for row in range(1, len(grid)):
        north_connections = [v for v in graph[grid[row - 1][0]] if v not in placed_vertices]
        assert len(north_connections) == 1

        vertex = north_connections[0]

        grid[row][0] = vertex
        placed_vertices.add(vertex)
        construct_rest_of_row(graph, grid, placed_vertices, row)

    return grid


def transform_coordinates(grid: Grid, row: int, column: int, rotation: int, mirror: bool) -> Coordinates:
    view_row = row
    view_column = column

    for _ in range(rotation):
        view_row, view_column = view_column, len(grid) - view_row - 1

    return (view_row, view_column) if not mirror else (view_row, len(grid) - view_column - 1)


def get_anchor_positions(grid: Grid) -> dict[str, Coordinates]:
    anchor_positions = dict()

    for row in range(len(grid)):
        for column in range(len(grid[row])):
            vertex = grid[row][column]

            if vertex in ANCHORS:
                anchor_positions[vertex] = (row, column)

    return anchor_positions


def get_anchor_transformation(grid: Grid) -> tuple[int, bool, Coordinates]:  # -> rotation, mirror, translation
    anchor_positions = get_anchor_positions(grid)

    for rotation, mirror in [(r, t) for r in range(4) for t in [False, True]]:
        is_correct = True
        translation: tuple[int, int] | None = None

        for anchor, (anchor_row, anchor_column) in anchor_positions.items():
            t_row, t_column = transform_coordinates(grid, anchor_row, anchor_column, rotation, mirror)
            desired_row, desired_column = ANCHORS[anchor]
            t = desired_row - t_row, desired_column - t_column

            if translation is None:
                translation = t

            if t != translation:
                is_correct = False
                break

        if is_correct:
            assert translation is not None
            return rotation, mirror, translation

    assert False


def parse_input(filename: str) -> Graph:
    graph: dict[str, set[str]] = dict()

    with open(filename) as input_file:
        for line in input_file:
            vertex, connected = line.strip().split('-')
            vertex_connections = graph.get(vertex, set())
            graph[vertex] = vertex_connections

            for connected_vertex in connected.split(','):
                vertex_connections.add(connected_vertex)

                connected_vertex_connections = graph.get(connected_vertex, set())
                graph[connected_vertex] = connected_vertex_connections

                connected_vertex_connections.add(vertex)

    return graph


def main() -> None:
    graph = parse_input(INPUT_FILE)
    grid = construct_square_grid(graph)
    grid_side = len(grid)

    print('--- Part 1 ---')
    print(f'ID of the light in the middle: {grid[grid_side // 2][grid_side // 2]}\n')

    row, column = 0, 0
    for row_index, vertices in enumerate(grid):
        for column_index, vertex in enumerate(vertices):
            if vertex == SPECIAL_VALUE:
                row, column = row_index, column_index

    rotation, mirror, (row_translation, column_translation) = get_anchor_transformation(grid)
    row, column = transform_coordinates(grid, row, column, rotation, mirror)

    print('--- Part 2 ---')
    print(f'Coordinates of light with ID {SPECIAL_VALUE}: {row + row_translation}, {column + column_translation}\n')


if __name__ == '__main__':
    main()
