INPUT_FILE = 'input'


def is_n_repetition(value: str, n: int) -> bool:
    if len(value) % n != 0:
        return False

    segment_length = len(value) // n
    for i in range(segment_length):
        for segment_number in range(1, n):
            if value[i] != value[segment_number * segment_length + i]:
                return False

    return True


def is_invalid_id(value: int) -> bool:
    return is_n_repetition(str(value), 2)


def is_invalid_id_strict(value: int) -> bool:
    value_str = str(value)

    for l in range(len(value_str), 1, -1):
        if is_n_repetition(value_str, l):
            return True

    return False


def main() -> None:
    with open(INPUT_FILE) as input_file:
        intervals = input_file.readline().split(',')

    accumulator = 0
    accumulator_strict = 0

    for interval in intervals:
        bounds = interval.split('-')
        lower_bound, upper_bound = int(bounds[0]), int(bounds[1])

        for value in range(lower_bound, upper_bound + 1):
            if is_invalid_id(value):
                accumulator += value

            if is_invalid_id_strict(value):
                accumulator_strict += value

    print('--- Part 1 ---')
    print(f'Invalid IDs sum: {accumulator}\n')

    print('--- Part 2 ---')
    print(f'Invalid IDs sum: {accumulator_strict}')


if __name__ == '__main__':
    main()
