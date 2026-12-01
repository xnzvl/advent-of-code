INPUT_FILE = 'input'

ids: dict[int, int] = dict()

with open(INPUT_FILE) as input_file:
    for line in input_file:
        parsed_id = int(line)
        ids[parsed_id] = ids.get(parsed_id, 0) + 1

occurrence = list(ids.items())
occurrence.sort(key=lambda item: item[1])

print('--- Part 1 ---\n')

print('Three most common IDs are:')
print(f'{occurrence[-1][0]}, {occurrence[-2][0]}, {occurrence[-3][0]}\n')

print('Their product is:')
print(f'{occurrence[-1][0] * occurrence[-2][0] * occurrence[-3][0]}\n')

print('--- Part 2 ---\n')

print('Three least common IDs are:')
print(f'{occurrence[0][0]}, {occurrence[1][0]}, {occurrence[2][0]}\n')

print('Their product is:')
print(f'{occurrence[0][0] * occurrence[1][0] * occurrence[2][0]}\n')
