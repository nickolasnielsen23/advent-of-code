import sys

def part1(data):
    grid = data.splitlines()
    trees = set()
    square_count = 0

    last_col_idx = len(grid[0]) - 1
    last_row_idx = len(grid) - 1  

    for r, row in enumerate(grid):  
        for c, ch in enumerate(row):
            if ch == "#":
                trees.add((r, c))

    for (r1, c1) in trees:
        r2 = r1
        c2 = c1 
        
        while (r2 < last_row_idx) and (c2 < last_col_idx): 
            r2 += 1
            c2 += 1
            
            if grid[r2][c2] == "#":
                bottom_left_corner =  grid[r2][c1]
                top_right_corner = grid[r1][c2]

                if (top_right_corner == "#" and bottom_left_corner == "#"):
                    square_count += 1

    return(square_count) 

def part2(data):
    grid = data.splitlines()
    trees = set()
    square_count = 0


    for r, row in enumerate(grid):  
        for c, ch in enumerate(row):
            if ch == "#":
                trees.add((r, c))

    for (r1, c1) in trees:
        A = (r1, c1)

        for (r2, c2) in trees:
            B = (r2, c2)

            if (A == B): 
                continue

            dr = r2 - r1
            dc = c2 - c1

            rotate = (dc, -dr)

            C = tuple(a + b for a, b in zip(B, rotate))
            D = tuple(a + b for a, b in zip(A, rotate))

            if (C in trees and D in trees):
                square_count += 1        
    square_count = square_count // 4 
    
    return square_count 


data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
