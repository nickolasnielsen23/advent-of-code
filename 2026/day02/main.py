import sys


def parse(data: str):
    return data


def part1(data: str):
    program = parse(data)
    distance_traveled = 0
    current_letter_ptr = 0
    waypoint_colors = "roygbv" 
    for char in program:
        
        while True: 
            current_letter_ptr += 1
            distance_traveled += 1
            if current_letter_ptr == len(waypoint_colors):
                          current_letter_ptr = 0 
            if char == waypoint_colors[current_letter_ptr]: 
                            break

            

    return distance_traveled


def part2(data: str):
    rows = parse(data)
    waypoint_colors = "rvbgyo"
    best_array = []
    char_to_counts = {}

    for char in rows: 
        if char in char_to_counts: 
              char_to_counts[char] += 1
        else:
              char_to_counts[char] = 1

    for char in waypoint_colors: 
        for i in range(char_to_counts.get(char, 0)):
              best_array.append(char)

    best_string = "".join(best_array)

    return part1(best_string)


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
