import sys


def press(value: int, button: tuple):
    button_id, a, b = button

    match button_id:
        case "append":
            if value == 0:
                value = a
            else:
                value = int(str(value) + str(a))

        case "mul":
            value = value * a

        case "div":
            value = value // a

        case "replace":
            value = int(str(value).replace(str(a), str(b)))

        case "oct":
            value = int(format(value, "o"))

        case "bksp":
            if len(str(value)) == 1:
                value = 0
            else:
                value = int(str(value)[:-1])

    return value


def create_button_tuple(button_press: str) -> tuple:
    a, b = None, None

    if button_press[0] == "*":
        button_id = "mul"
        a = int(button_press[1:])

    elif button_press[0] == "/":
        button_id = "div"
        a = int(button_press[1:])

    elif "->" in button_press:
        button_id = "replace"
        a, b = button_press.split("->")

    elif button_press == "oct":
        button_id = "oct"

    elif button_press == "bksp":
        button_id = "bksp"

    else:
        button_id = "append"
        a = int(button_press)
    return (button_id, a, b)


def part1(data):
    buttons = []
    for b in data.split():
        buttons.append(b.strip("[]"))

    parsed_buttons = []
    for button in buttons:
        parsed_buttons.append(create_button_tuple(button))

    possible_outputs = set()

    for b1 in parsed_buttons:
        value_1 = press(0, b1)
        possible_outputs.add(value_1)

        for b2 in parsed_buttons:
            value_2 = press(value_1, b2)
            possible_outputs.add(value_2)

            for b3 in parsed_buttons:
                value_3 = press(value_2, b3)

                possible_outputs.add(value_3)

    return sum(possible_outputs)


def part2(data):
    buttons = []
    for b in data.split():
        buttons.append(b.strip("[]"))

    parsed_buttons = []

    for button in buttons:
        parsed_buttons.append(create_button_tuple(button))

    seen = set()
    next = set()

    seen.add(0)
    next.add(0)

    while next:
        found = set()
        for starting_value in next:
            for b in parsed_buttons:
                possible_output = press(starting_value, b)

                if possible_output not in seen:
                    if len(str(possible_output)) < 5:
                        found.add(possible_output)

        next = found
        seen |= next

    return sum(seen)


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
