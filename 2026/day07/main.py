import sys
import matplotlib.pyplot as plt

def create_list(instructions: list) -> list:
    locations = []

    for instruction in instructions:
        name, rest = instruction.split(" is ")

        if "from" in rest:
            kind = "from"
            a, b = rest.split(" from ")

            ax, ay = a.split(",")
            a = (int(ax), int(ay))

            value = (kind, a, b)

        elif "between" in rest: 
            kind = "between"
            _, letters = rest.split("between ")
            a, b = letters.split(" and ")

            value = (kind, a, b)

        else: 
            kind = "at"
            _, coords = rest.split("at ")
            x, y = coords.split(",")
            a = (int(x), int(y))

            value = (kind, a)

        locations.append(value)
    return locations 
    

def create_dict(instructions: list) -> dict: 

    locations = {}

    for instruction in instructions:
        name, rest = instruction.split(" is ")

        if "from" in rest:
            kind = "from"
            a, b = rest.split(" from ")

            ax, ay = a.split(",")
            a = (int(ax), int(ay))

            value = (kind, a, b)

        elif "between" in rest: 
            kind = "between"
            _, letters = rest.split("between ")
            a, b = letters.split(" and ")

            value = (kind, a, b)

        else: 
            kind = "at"
            _, coords = rest.split("at ")
            x, y = coords.split(",")
            a = (int(x), int(y))

            value = (kind, a)

        locations[name] = value
    return locations 

def locate(name: str, locations: dict) -> tuple: 

    instruction = locations[name]
    kind = instruction[0] 

    if kind == "from": 
        coords = instruction[1]
        a = instruction[2]

        x1, y1 = coords
        x2, y2 = locate(a, locations)

        x = x1 + x2
        y = y1 + y2
    elif kind == "between":
        a = instruction[1]
        b = instruction[2]
        ax, ay = locate(a, locations)
        bx, by = locate(b, locations)
        
        x = (ax + bx) // 2
        y = (ay + by) // 2 
    else: 
        x, y = instruction[1] 

    return (x, y)

def part1(data):
    instructions = data.splitlines()

    locations = create_dict(instructions)

    coords = locate("SHOVEL", locations)

    x, y = coords
    return f"{x},{y}"

def part2(data):
    instructions = data.splitlines()

    locations = create_list(instructions)


    


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
