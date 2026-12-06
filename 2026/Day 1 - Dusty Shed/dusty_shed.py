INPUT_FILE = 'input'


def parse_input(filename: str) -> dict[int, int]:
    ids: dict[int, int] = dict()

    with open(filename) as input_file:
        for line in input_file:
            parsed_id = int(line)
            ids[parsed_id] = ids.get(parsed_id, 0) + 1

    return ids


def main() -> None:
    ids = parse_input(INPUT_FILE)

    occurrences = list(ids.items())
    occurrences.sort(key=lambda item: item[1])

    print('--- Part 1 ---')
    print(f'Three most common IDs are: {occurrences[-1][0]}, {occurrences[-2][0]}, {occurrences[-3][0]}')
    print(f'Their product is: {occurrences[-1][0] * occurrences[-2][0] * occurrences[-3][0]}\n')

    print('--- Part 2 ---')
    print(f'Three least common IDs are: {occurrences[0][0]}, {occurrences[1][0]}, {occurrences[2][0]}')
    print(f'Their product is: {occurrences[0][0] * occurrences[1][0] * occurrences[2][0]}\n')


if __name__ == '__main__':
    main()
