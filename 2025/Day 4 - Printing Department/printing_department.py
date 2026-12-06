Diagram = list[list[str]]
Coordinates = tuple[int, int]


EMPTY = '.'
INPUT_FILE = 'input'
ROLL_OF_PAPER = '@'


def count_rolls_nearby(diagram: Diagram, row: int, col: int) -> int:
    nearby_rolls = 0

    min_row_offset = -1 if row > 0 else 0
    max_row_offset = 1 if row < (len(diagram) - 1) else 0

    min_col_offset = -1 if col > 0 else 0
    max_col_offset = 1 if col < (len(diagram[row]) - 1) else 0

    for row_offset in range(min_row_offset, max_row_offset + 1):
        for col_offset in range(min_col_offset, max_col_offset + 1):
            if row_offset == 0 and col_offset == 0:
                continue

            if diagram[row + row_offset][col + col_offset] == ROLL_OF_PAPER:
                nearby_rolls += 1

    return nearby_rolls


def get_accessible_rolls(diagram: Diagram) -> list[Coordinates]:
    accessible_rolls_coordinates: list[Coordinates] = list()

    for row_number, row in enumerate(diagram):
        for col_number, char in enumerate(row):
            if char == ROLL_OF_PAPER and count_rolls_nearby(diagram, row_number, col_number) < 4:
                accessible_rolls_coordinates.append((row_number, col_number))

    return accessible_rolls_coordinates


def remove_accessible_rolls(diagram: Diagram) -> int:
    removed = 0

    accessible_rolls_coordinates = get_accessible_rolls(diagram)
    while len(accessible_rolls_coordinates) > 0:
        for row, col in accessible_rolls_coordinates:
            diagram[row][col] = EMPTY

        removed += len(accessible_rolls_coordinates)
        accessible_rolls_coordinates = get_accessible_rolls(diagram)

    return removed


def main() -> None:
    with open(INPUT_FILE) as input_file:
        raw_diagram = input_file.readlines()

    diagram = [list(row.strip()) for row in raw_diagram]

    accessible_rolls = len(get_accessible_rolls(diagram))
    print('--- Part 1 ---')
    print(f'Accessible rolls: {accessible_rolls}\n')

    removed_rolls = remove_accessible_rolls(diagram)
    print('--- Part 2 ---')
    print(f'Removed rolls: {removed_rolls}\n')


if __name__ == '__main__':
    main()
