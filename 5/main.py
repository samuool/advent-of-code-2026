from collections import deque
from enum import Enum
from pathlib import Path
from typing import Deque, Optional

def parse_input(file_path: Path)->list[str]:
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read().strip().split(' ')

class Op(Enum):
    APPEND = ''
    MULTIPLY = '*'
    DIVIDE = '/'
    REPLACE = '->'
    OCTAL = 'oct'
    BACKSPACE = 'bksp'

def parse_op_string(op: str)->tuple[Op, list[int]]:
    op = op.replace('[', '').replace(']', '')
    digits: list[int] = [int(char) for char in op if char.isdigit()]
    op = "".join(char for char in op if not char.isdigit())
    return Op(op), digits

def apply(num: int, op: Op, digits: list[int])->int:
    new_num = 0
    match op:
        case Op.APPEND:
            new_num = (num * 10) + digits[0]
        case Op.MULTIPLY:
            new_num = num * digits[0]
        case Op.DIVIDE:
            new_num =  num // digits[0]
        case Op.REPLACE:
            new_num = int(str(num).replace(str(digits[0]), str(digits[1])))
        case Op.OCTAL:
            new_num = int(format(num, 'o'))
        case Op.BACKSPACE:
            new_num = num // 10

    if(new_num > 9999):
        return num
    return new_num

def find_reachable_nums(ops: list[tuple[Op, list[int]]])->int:
    nums: set[int] = set()
    to_visit: deque[int] = deque()
    to_visit.append(0)

    while to_visit:
        num = to_visit.popleft()
        if(num in nums):
            continue
        for op in ops:
            new_num: int = apply(num, op[0], op[1])
            to_visit.append(new_num)
            nums.add(num)

    total: int = 0
    for num in nums:
        total = total + num

    return total




file_path = Path(__file__).resolve().parent / 'input.txt'
raw_ops: list[str] = parse_input(file_path)
ops: list[tuple[Op, list[int]]] = []
for raw_op in raw_ops:
    ops.append(parse_op_string(raw_op))
print(find_reachable_nums(ops))
