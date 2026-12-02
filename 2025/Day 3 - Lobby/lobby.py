INPUT_FILE = 'input'


def largest_from_range(value: str, start: int, end: int) -> tuple[int, int]:
    largest = 0
    largest_i = 0

    for i in range(start, end):
        integer = int(value[i])

        if integer > largest:
            largest = integer
            largest_i = i

        if integer == 9:
            break

    return largest, largest_i


def digits_to_int(digits: list[int]) -> int:
    accumulator = 0
    factor = 1

    for i in range(len(digits)):
        accumulator += digits[- i - 1] * factor
        factor *= 10

    return accumulator


def largest_possible_joltage(bank: str, batteries: int) -> int:
    bank_length = len(bank)

    active_batteries: list[int] = list()
    last_index = -1

    for i in range(batteries):
        largest, largest_i = largest_from_range(bank, last_index + 1, bank_length - batteries + i + 1)
        last_index = largest_i
        active_batteries.append(largest)

    return digits_to_int(active_batteries)


def main() -> None:
    with open(INPUT_FILE) as input_file:
        banks = input_file.readlines()

    accumulator = 0
    accumulator_with_override = 0

    for bank in banks:
        accumulator += largest_possible_joltage(bank.strip(), 2)
        accumulator_with_override += largest_possible_joltage(bank.strip(), 12)

    print('--- Part 1 ---')
    print(f'Total joltage: {accumulator}\n')

    print('--- Part 2 ---')
    print(f'Total joltage: {accumulator_with_override}\n')


if __name__ == '__main__':
    main()
