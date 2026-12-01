import sys


def parse(data: str):
    return data.splitlines()


def part1(data: str):
    rows = parse(data)

    id_to_count = {} 
    product = 1
    for row in rows:
        if row in id_to_count:
            id_to_count[row] += 1
        else: 
            id_to_count[row] = 1

    sorted_counts = sorted(id_to_count.items(), key=lambda item: item[1], reverse=True)
    for val, _ in sorted_counts[:3]: 
        product *= int(val)
        
    return product


def part2(data: str):
    rows = parse(data)

    id_to_count = {} 
    product = 1
    for row in rows:
        if row in id_to_count:
            id_to_count[row] += 1
        else: 
            id_to_count[row] = 1

    sorted_counts = sorted(id_to_count.items(), key=lambda item: item[1], )
    for val, _ in sorted_counts[:3]:
        product *= int(val)
        
    return product


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
