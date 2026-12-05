from itertools import product


INPUT_FILE = 'input'
BUTTON_PRESSES = 3
MAX_DIGITS = 4


def press_button(button: str, value: int, max_digits: int | None = None) -> int:
    new_value = 0

    match list(button[1:-1]):
        case [x]:
            new_value = value * 10 + int(x)
        case ['*', x]:
            new_value = value * int(x)
        case ['/', x]:
            new_value = value // int(x)
        case [x, '-', '>', y]:
            new_value = int(str(value).replace(x, y))
        case ['o', 'c', 't']:
            new_value = int(oct(value)[2:])
        case ['b', 'k', 's', 'p']:
            new_value = value // 10

    if max_digits is not None and new_value >= pow(10, max_digits):
        return value

    return new_value


def process_button_sequence(buttons: tuple[str, ...]) -> int:
    value = 0

    for button in buttons:
        value = press_button(button, value)

    return value


def sum_distinct_results(buttons: list[str], presses: int) -> int:
    results: set[int] = set()

    sequences = [
        t
        for length in range(1, presses + 1)
        for t in product(buttons, repeat=length)
    ]

    for sequence in sequences:
        results.add(process_button_sequence(sequence))

    return sum(results)


def sum_all_possible_distinct_results(buttons: list[str]) -> int:
    results: set[int] = set()
    values = [0]

    while values:
        value = values.pop()
        if value in results:
            continue

        results.add(value)

        for button in buttons:
            new_value = press_button(button, value, MAX_DIGITS)

            if new_value != value:
                values.append(new_value)

    return sum(results)


def main() -> None:
    with open(INPUT_FILE) as input_file:
        buttons = input_file.readline().split()

    sum_max_3_presses = sum_distinct_results(buttons, BUTTON_PRESSES)

    print('--- Part 1 ---')
    print(f'Sum: {sum_max_3_presses}\n')

    sum_all_possible = sum_all_possible_distinct_results(buttons)

    print('--- Part 2 ---')
    print(f'Sum: {sum_all_possible}\n')


if __name__ == '__main__':
    main()
