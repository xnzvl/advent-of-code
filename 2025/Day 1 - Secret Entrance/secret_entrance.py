INPUT_FILE = 'input'
MAX_DIAL_VALUE = 99


def main() -> None:
    dial = 50
    zero_stops_counter = 0
    zero_cross_counter = 0

    with open(INPUT_FILE) as input_file:
        for line in input_file:
            # I believe this for-loop could be way simpler with // and %,
            # but I didn't manage to make it readable and working at the same time

            for _ in range(int(line[1:])):
                dial += (1 if line[0] == 'R' else -1)

                if dial == MAX_DIAL_VALUE + 1:
                    dial = 0
                if dial == -1:
                    dial = MAX_DIAL_VALUE

                if dial == 0:
                    zero_cross_counter += 1

            if dial == 0:
                zero_stops_counter += 1

    print('--- Part 1 ---')
    print(f'Zero counter: {zero_stops_counter}\n')

    print('--- Part 2 ---')
    print(f'Zero counter: {zero_cross_counter}\n')


if __name__ == '__main__':
    main()
