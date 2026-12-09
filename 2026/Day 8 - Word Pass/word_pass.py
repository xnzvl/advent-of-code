INPUT_FILE = 'input'
PASSWORD_START_OFFSET = 100000000000000


def expand_seed(seed: str, length: int) -> str:
    expanded = list(seed)
    n = 0

    while len(expanded) < length:
        for i in range(2 * n, n - 1, -1):
            expanded.append(expanded[i])

        n += 1

    return ''.join(expanded)


def parse_input(filename: str) -> tuple[str, int, int]:
    with open(filename) as input_file:
        lines = input_file.readlines()

        seed = lines[0].split(':')[1].strip()
        start = lines[1].split(':')[1].strip()
        password_length = lines[2].split(':')[1].strip()

    return seed, int(start), int(password_length)


def main() -> None:
    seed, start, length = parse_input(INPUT_FILE)
    expanded = expand_seed(seed, start + length)

    print('--- Part 1 ---')
    print(f'Password: {expanded[start - 1:start + length - 1]}\n')

    print('--- Part 2 ---')
    print('Password: [unknown]\n')


if __name__ == '__main__':
    main()
