INPUT_FILE  = 'input'
ILLEGIBLE = '?'
EMPTY = ''


def required_instructions_to_reprint(barcode: str) -> int:
    barcode_length = len(barcode)
    unique_instructions = set(barcode)
    unique_instructions.discard(ILLEGIBLE)
    min_instructions = max(len(unique_instructions), 1)

    for instruction_count in range(min_instructions, barcode_length + 1):
        instructions: list[str] = [EMPTY for _ in range(instruction_count)]
        is_valid_instruction_count = True

        for i in range(barcode_length):
            instruction_i = i % instruction_count
            barcode_char = barcode[i]

            if barcode_char == ILLEGIBLE or instructions[instruction_i] == barcode_char:
                continue
            elif instructions[instruction_i] == EMPTY:
                instructions[instruction_i] = barcode_char
            else:
                is_valid_instruction_count = False
                break

        if is_valid_instruction_count:
            return instruction_count

    assert False


def main() -> None:
    with open(INPUT_FILE) as input_file:
        barcodes = input_file.readlines()

    required_instructions = 0
    for barcode in barcodes:
        required_instructions += required_instructions_to_reprint(barcode.strip())

    print('--- Part 1 ---')
    print(f'Required instructions: {required_instructions}\n')

    giant_barcode = ''.join(barcodes).replace('\n', '')
    required_instructions_for_giant = required_instructions_to_reprint(giant_barcode)

    print('--- Part 2 ---')
    print(f'Required instructions: {required_instructions_for_giant}\n')


if __name__ == '__main__':
    main()
