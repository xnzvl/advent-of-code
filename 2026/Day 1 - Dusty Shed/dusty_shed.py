INPUT_FILE = 'input'


def get_occurrences() -> list[tuple[int, int]]:
    ids: dict[int, int] = dict()

    with open(INPUT_FILE) as input_file:
        for line in input_file:
            parsed_id = int(line)
            ids[parsed_id] = ids.get(parsed_id, 0) + 1

    occurrences = list(ids.items())
    occurrences.sort(key=lambda item: item[1])

    return occurrences


def main() -> None:
    occurrence = get_occurrences()
    print('--- Part 1 ---')
    print(f'Three most common IDs are: {occurrence[-1][0]}, {occurrence[-2][0]}, {occurrence[-3][0]}')
    print(f'Their product is: {occurrence[-1][0] * occurrence[-2][0] * occurrence[-3][0]}\n')

    print('--- Part 2 ---')
    print(f'Three least common IDs are: {occurrence[0][0]}, {occurrence[1][0]}, {occurrence[2][0]}')
    print(f'Their product is: {occurrence[0][0] * occurrence[1][0] * occurrence[2][0]}\n')


if __name__ == '__main__':
    main()
