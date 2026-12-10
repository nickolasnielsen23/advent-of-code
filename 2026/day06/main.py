import math
import sys

import numpy as np


def part1(data):
    lines = data.splitlines()
    graph = {}

    for line in lines:
        light_str, links_str = line.split("-")

        light = int(light_str)
        neighbors = {int(x) for x in links_str.split(",")}

        if light not in graph:
            graph[light] = set()

        graph[light] |= neighbors

        for neighbor in neighbors:
            if neighbor not in graph:
                graph[neighbor] = set()

            graph[neighbor].add(light)

    corners = set()

    for light, neighbors in graph.items():
        if len(neighbors) == 2:
            corners.add(light)

    size = math.isqrt(len(graph))

    candidates = set(graph)

    for corner in corners:
        level = set()

        for neighbor in graph[corner]:
            level.add(neighbor)

        for _ in range(size - 2):
            next_level = set()

            for light in level:
                for neighbor in graph[light]:
                    next_level.add(neighbor)

            level = next_level

        candidates &= level

    return candidates.pop()


def part2(data):
    lines = data.splitlines()
    graph = {}

    for line in lines:
        light_str, links_str = line.split("-")

        light = int(light_str)
        neighbors = {int(x) for x in links_str.split(",")}

        if light not in graph:
            graph[light] = set()

        graph[light] |= neighbors

        for neighbor in neighbors:
            if neighbor not in graph:
                graph[neighbor] = set()

            graph[neighbor].add(light)

    corners = []

    for light, neighbors in graph.items():
        if len(neighbors) == 2:
            corners.append(light)

    size = math.isqrt(len(graph))

    cell_to_pos = {}
    pos_to_cell = {}

    pos_to_cell[(0, 0)] = corners[0]
    cell_to_pos[corners[0]] = (0, 0)

    a, b = graph[corners[0]]

    pos_to_cell[(0, 1)] = a
    cell_to_pos[a] = (0, 1)

    for i in range(2, size):
        light = None

        neighbor = pos_to_cell[(0, i - 1)]

        current_cell_options = graph[neighbor]

        for option in current_cell_options:
            if len(graph[option]) < 4 and option not in cell_to_pos:
                light = option

        pos_to_cell[(0, i)] = light
        cell_to_pos[light] = (0, i)

    for row in range(1, size):
        for col in range(size):
            light = None
            light_above = pos_to_cell[(row - 1, col)]
            options = graph[light_above]

            for option in options:
                if option not in cell_to_pos:
                    light = option

            pos_to_cell[(row, col)] = light
            cell_to_pos[light] = (row, col)

    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026

    a_grid = cell_to_pos[1]
    b_grid = cell_to_pos[2]
    c_grid = cell_to_pos[3]

    grid_delta_2 = np.array(b_grid) - np.array(a_grid)
    grid_delta_3 = np.array(c_grid) - np.array(a_grid)
    grid_rows = np.stack([grid_delta_2, grid_delta_3])

    a_real = anchors[1]
    b_real = anchors[2]
    c_real = anchors[3]

    real_delta_2 = np.array(b_real) - np.array(a_real)
    real_delta_3 = np.array(c_real) - np.array(a_real)
    real_rows = np.stack([real_delta_2, real_delta_3])

    W = np.linalg.solve(grid_rows, real_rows)

    target_grid_delta = np.array(cell_to_pos[target]) - np.array(a_grid)

    target_real = np.array(a_real) + target_grid_delta @ W
    target_real = np.rint(target_real).astype(int)

    x_target, y_target = target_real
    return f"{x_target},{y_target}"


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
