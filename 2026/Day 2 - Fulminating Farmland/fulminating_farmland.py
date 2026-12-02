INPUT_FILE = 'input'
WAYPOINT_SEQUENCE = 'roygbv'


def travel(program: str) -> int:
    waypoint_sequence_length = len(WAYPOINT_SEQUENCE)

    distance = 0
    program_i = 0

    while program_i < len(program):
        distance += 1

        if program[program_i] == WAYPOINT_SEQUENCE[distance % waypoint_sequence_length]:
            program_i += 1

    return distance


def to_histogram(program: str) -> dict[str, int]:
    histogram: dict[str, int] = dict()

    for waypoint in program:
        histogram[waypoint] = histogram.get(waypoint, 0) + 1

    return histogram


def travel_with_trick(program: str) -> int:
    histogram = to_histogram(program)
    tricked_program = ''

    waypoint_sequence_length = len(WAYPOINT_SEQUENCE)
    for i in range(waypoint_sequence_length):
        waypoint = WAYPOINT_SEQUENCE[(-i) % waypoint_sequence_length]
        tricked_program += waypoint * histogram.get(waypoint, 0)

    return travel(tricked_program)


def main() -> None:
    with open(INPUT_FILE) as input_file:
        program = input_file.readline()

    distance = travel(program.strip())
    print('--- Part 1 ---')
    print(f'Distance: {distance}\n')

    distance_with_trick = travel_with_trick(program.strip())
    print('--- Part 2 ---')
    print(f'Distance: {distance_with_trick}\n')


if __name__ == '__main__':
    main()
