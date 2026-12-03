INPUT_FILE = 'input'
TREE = '#'


def count_squares_for_tree(forest: list[str], row: int, col: int, include_rotated: bool) -> int:
    squares = 0

    to_left_edge = len(forest[row]) - col
    to_bottom_edge = len(forest) - row

    for x_offset in range(1, min(to_left_edge, to_bottom_edge)):
        max_y_offset = row if include_rotated else 0

        for y_offset in range(min(to_left_edge - x_offset, max_y_offset + 1)):
            if forest[row - y_offset][col + x_offset] != TREE:
                continue
            if forest[row + x_offset - y_offset][col + x_offset + y_offset] != TREE:
                continue
            if forest[row + x_offset][col + y_offset] != TREE:
                continue

            squares += 1

    return squares


def count_tree_squares(forest: list[str], include_rotated: bool) -> int:
    squares = 0

    for row, line in enumerate(forest):
        for col, cell in enumerate(line):
            if cell == TREE:
                squares += count_squares_for_tree(forest, row, col, include_rotated)

    return squares


def main() -> None:
    with open(INPUT_FILE) as input_file:
        forest = input_file.readlines()

    tree_squares = count_tree_squares(forest, False)
    print('--- Part 1 ---')
    print(f'Tree squares: {tree_squares}\n')

    tree_squares_including_rotated = count_tree_squares(forest, True)
    print('--- Part 2 ---')
    print(f'Tree squares: {tree_squares_including_rotated}\n')


if __name__ == '__main__':
    main()
