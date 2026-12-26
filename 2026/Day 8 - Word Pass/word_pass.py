INPUT_FILE = 'input'
PASSWORD_START_OFFSET = 100_000_000_000_000


def expand_seed(seed: str, length: int) -> str:
    expanded = list(seed)
    n = 0

    while len(expanded) < length:
        for i in range(2 * n, n - 1, -1):
            expanded.append(expanded[i])

        n += 1

    return ''.join(expanded)


def compute_jumps(seed: str, length: int) -> list[int]:
    jumps = [len(seed)]

    while jumps[-1] < length:
        last_jump = jumps[-1]
        jumps.append(last_jump + len(jumps))

    return jumps


def get_password_char(seed: str, index: int, jumps: list[int]) -> str:
    if index < len(seed):
        return seed[index]

    step = len(jumps) - 1
    while jumps[step] > index:
        step -= 1

    jump = jumps[step]
    local_index = index - jump

    middle = step / 2
    mirrored_local_index = local_index - int((local_index - middle) * 2)
    mirrored_index = jump + mirrored_local_index

    global_index = mirrored_index - jump + step

    return get_password_char(seed, global_index, jumps)


def parse_input(filename: str) -> tuple[str, int, int]:
    with open(filename) as input_file:
        lines = input_file.readlines()

        seed = lines[0].split(':')[1].strip()
        start = lines[1].split(':')[1].strip()
        password_length = lines[2].split(':')[1].strip()

    return seed, int(start), int(password_length)


def main() -> None:
    seed, start, length = parse_input(INPUT_FILE)

    jumps = compute_jumps(seed, start + length)

    print('--- Part 1 ---')
    print('Password: ', end='')
    for i in range(length):
        print(get_password_char(seed, start + i - 1, jumps), end='')
    print('\n')

    jumps = compute_jumps(seed, start + length + PASSWORD_START_OFFSET)

    print('--- Part 2 ---')
    print('Password: ', end='')
    for i in range(length):
        print(get_password_char(seed, start + PASSWORD_START_OFFSET + i - 1, jumps), end='')
    print('\n')


if __name__ == '__main__':
    main()
