import sys
"""
ex: o??v???y

split input into lines, each is a barcode
for each barcode, guess and check k = 1, 2, 3, 4 up until the length of the barcode
the first check that passes is the answer

check: 
for each pos in barcode
    if ? skip


"""

def check_barcode(barcode: str, k: int) -> bool:
    itos = {}

    for idx, char in enumerate(barcode):
        if char == "?": 
            continue

        instr = idx % k 

        if instr in itos: 
            if itos[instr] != char:
                return False
        else: 
            itos[instr] = char
        
    return True

def part1(data):
    barcodes = data.splitlines()
    total_instructions = 0


    for barcode in barcodes: 
        for k in range(1, len(barcode) + 1):
            is_valid = check_barcode(barcode, k)

            if is_valid:
                total_instructions += k
                break        

    return total_instructions

def part2(data):
    mega_barcode = "".join(data.splitlines())

    for k in range(1, len(mega_barcode) + 1):
            is_valid = check_barcode(mega_barcode, k)

            if is_valid:
                return k

    return len(mega_barcode)
                        

data = sys.stdin.read().strip()
print(part1(data))
print(part2(data))
