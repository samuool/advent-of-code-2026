from collections.abc import Callable
from pathlib import Path

def parse_input(file_path: Path)->list[int]:
    nums = []
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        str_nums = content.split('\n')
        for str_num in str_nums:
            if(str_num == ''):
                continue
            nums.append(int(str_num))

    return nums

def compare_pair(item_1:tuple[int, int], item_2:tuple[int, int])->bool:
    return item_1[1] > item_2[1]
def compare_pair_less(item_1:tuple[int, int], item_2:tuple[int, int])->bool:
    return item_1[1] < item_2[1]

def count_top_3(nums: list[int], comparator: Callable)->int:
    freq_map = {}
    for num in nums:
        if(freq_map.get(num) is None):
            freq_map[num] = 0
        freq_map[num] = freq_map[num] + 1

    bag = Bag(comparator=comparator)

    for key, value in freq_map.items():
        bag.push((key, value))

    product = 1
    for i in range(3):
        product = product * (bag.pop()[0])

    return product

class Bag:

    def __init__(self, comparator: Callable) -> None:
        self.comparator = comparator
        self.bag = []

    def push(self, item: tuple[int, int]):
        for i in range(len(self.bag)):
            if(self.comparator(item, self.bag[i])):
                self.bag = self.bag[:i] + [item] + self.bag[i:]
                return
        self.bag.append(item)

    def pop(self)->tuple[int, int]:
        if(len(self.bag[0]) == 0):
            raise Exception('Bag is empty')
        popped = self.bag[0]
        self.bag = self.bag[1:]
        return popped

file_path = Path(__file__).resolve().parent / 'input.txt'
nums = parse_input(file_path)
print(count_top_3(nums, compare_pair))
print(count_top_3(nums, compare_pair_less))
