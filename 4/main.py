from pathlib import Path

colors: list[str] = [
        'r',
        'o',
        'y',
        'g',
        'b',
        'v'
        ]

def parse_input(file_path: Path)->list[str]:
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read().strip().split('\n')

def minimum_instruction_length(master_barcode: str)->int:
    for i in range(len(master_barcode)):
        for j in range(i+1, len(master_barcode)):
            # If there are ? in the barcode we need to test w/ different permutations
            candidates: list[str] = []
            add_possible_barcodes('', 0, master_barcode[i:j], candidates)

            for candidate in candidates:
                if(test_barcode(barcode=candidate, master_code=master_barcode)):
                    return len(candidate)
    return len(master_barcode)

def add_possible_barcodes(current_code: str, pos: int, barcode: str, barcodes: list[str]):
    if(len(current_code) == len(barcode)):
        barcodes.append(current_code)
        return
    if(barcode[pos] != '?'):
        add_possible_barcodes(current_code+barcode[pos], pos+1, barcode, barcodes)
        return
    for color in colors:
        add_possible_barcodes(current_code+color, pos+1, barcode, barcodes)

def test_barcode(barcode: str, master_code:str)->bool:
    for i in range(0, len(master_code)):
        if(master_code[i] == '?'):
            continue
        if(barcode[i%len(barcode)] == '?'):
            barcode = barcode[:i%len(barcode)] + master_code[i] + barcode[i%len(barcode) + 1:]
            continue
        if(barcode[i%len(barcode)] != master_code[i]):
            return False
    return True

def fast_min_length(code: str)->int:
    for i in range(1, len(code)):
        if(test_barcode(code[:i], code)):
            return i
    return len(code)


file_path = Path(__file__).resolve().parent / 'input.txt'
codes: list[str] = parse_input(file_path=file_path)
total: int = 0
super_code: str = ''
for code in codes:
    total = total + fast_min_length(code)
    super_code = super_code + code
print(total)
print(fast_min_length(super_code))
