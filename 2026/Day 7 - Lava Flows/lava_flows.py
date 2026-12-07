Locations = dict[str, list[str]]
Coordinates = tuple[int, int]


INPUT_FILE = 'input'
SHOVEL = 'SHOVEL'
BARREL_OF_QUANTUM_UNCERTAINTY = 'X'


class InstructionType:
    AT = 'AT'
    FROM = 'FROM'
    BETWEEN = 'BETWEEN'
    ACROSS = 'ACROSS'


def to_coordinates(value: str) -> Coordinates:
    x_str, y_str = value.split(',')
    return int(x_str), int(y_str)


def resolve_from_instruction(
        locations: Locations,
        location: str,
        parts: list[str],
        result: dict[str, Coordinates],
        relevant_locations: dict[str, int]
) -> None:
    from_location = parts[1]
    direction_x, direction_y = to_coordinates(parts[2])

    resolve_relevant_positions(locations, from_location, result, relevant_locations)
    if from_location not in result:
        return

    from_location_x, from_location_y = result[from_location]
    result[location] = from_location_x + direction_x, from_location_y + direction_y


def resolve_between_instruction(
        locations: Locations,
        location: str,
        parts: list[str],
        result: dict[str, Coordinates],
        relevant_locations: dict[str, int]
) -> None:
    location_a, location_b = parts[1], parts[2]

    resolve_relevant_positions(locations, location_a, result, relevant_locations)
    if location_a not in result:
        return

    resolve_relevant_positions(locations, location_b, result, relevant_locations)
    if location_b not in result:
        return

    a_x, a_y = result[location_a]
    b_x, b_y = result[location_b]

    result[location] = (a_x + b_x) // 2, (a_y + b_y) // 2


def resolve_across_instruction(
        locations: Locations,
        location: str,
        parts: list[str],
        result: dict[str, Coordinates],
        relevant_locations: dict[str, int]
) -> None:
    middle_location = parts[1]
    across_location = parts[2]

    resolve_relevant_positions(locations, middle_location, result, relevant_locations)
    if middle_location not in result:
        return

    resolve_relevant_positions(locations, across_location, result, relevant_locations)
    if across_location not in result:
        return

    middle_position_x, middle_position_y = result[middle_location]
    across_position_x, across_position_y = result[across_location]

    direction_x = across_position_x - middle_position_x
    direction_y = across_position_y - middle_position_y

    result[location] = middle_position_x - direction_x, middle_position_y - direction_y


def resolve_relevant_positions(
        locations: Locations, location: str, result: dict[str, Coordinates], instruction_in_use: dict[str, int]
) -> None:
    if location in result:
        return

    iiu = instruction_in_use.get(location, -1)

    # for instruction in locations[location]:
    for i in range(iiu + 1, len(locations[location])):
        instruction_in_use[location] = i
        instruction = locations[location][i]

        parts = instruction.split()
        match parts[0]:
            case InstructionType.AT:
                result[location] = to_coordinates(parts[1])
            case InstructionType.FROM:
                resolve_from_instruction(locations, location, parts, result, instruction_in_use)
            case InstructionType.BETWEEN:
                resolve_between_instruction(locations, location, parts, result, instruction_in_use)
            case InstructionType.ACROSS:
                resolve_across_instruction(locations, location, parts, result, instruction_in_use)
            case _:
                assert False

        if location in result:
            break

    instruction_in_use[location] = iiu


def locations_add(locations: Locations, location: str, instruction: str) -> None:
    instructions = locations.get(location, list())
    instructions.append(instruction)
    locations[location] = instructions


def parse_from(locations: Locations, location: str, instruction_parts: list[str]) -> None:
    other_location = instruction_parts[2]
    direction = instruction_parts[0]
    direction_x, direction_y = to_coordinates(direction)

    locations_add(locations, location, f'{InstructionType.FROM} {other_location} {direction}')
    locations_add(locations, other_location, f'{InstructionType.FROM} {location} {-direction_x},{-direction_y}')


def parse_between(locations: Locations, location: str, instruction_parts: list[str]) -> None:
    location_a = instruction_parts[1]
    location_b = instruction_parts[3]

    locations_add(locations, location, f'{InstructionType.BETWEEN} {location_a} {location_b}')
    locations_add(locations, location_a, f'{InstructionType.ACROSS} {location} {location_b}')
    locations_add(locations, location_b, f'{InstructionType.ACROSS} {location} {location_a}')


def parse_input(filename: str) -> Locations:
    locations: Locations = dict()

    with open(filename) as input_file:
        for line in input_file:
            location, raw_instruction = line.strip().split(' is ')
            instruction_parts = raw_instruction.split()

            if instruction_parts[0] == 'at':
                locations_add(locations, location, f'{InstructionType.AT} {instruction_parts[1]}')
            elif instruction_parts[1] == 'from':
                parse_from(locations, location, instruction_parts)
            elif instruction_parts[0] == 'between':
                parse_between(locations, location, instruction_parts)

    return locations


def main() -> None:
    locations = parse_input(INPUT_FILE)
    result: dict[str, Coordinates] = dict()

    resolve_relevant_positions(locations, SHOVEL, result, dict())
    shovel_x, shovel_y = result[SHOVEL]
    print('--- Part 1 ---')
    print(f'SHOVEL is at {shovel_x},{shovel_y}\n')

    resolve_relevant_positions(locations, BARREL_OF_QUANTUM_UNCERTAINTY, result, dict())
    barrel_x, barrel_y = result[BARREL_OF_QUANTUM_UNCERTAINTY]
    print('--- Part 2 ---')
    print(f'Barrel of quantum uncertainty is at {barrel_x}{barrel_y}\n')


if __name__ == '__main__':
    main()
