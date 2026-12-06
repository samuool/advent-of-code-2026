from pathlib import Path

def parse_input(file_path: Path)->list[str]:
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip().split('\n')
        return content

def count_squares(rows: list[str])->int:
    squares: int = 0
    for i in range(len(rows)):
        for j in range(len(rows[i])):
            row: str = rows[i]
            if(row[j] != '#'):
                continue
            candidates = find_candidates(rows, j, i)
            for candidate in candidates:
                if(not test_pair(rows, [j, i], candidate)):
                    continue
                squares = squares + 1
    return squares

def find_candidates(rows: list[str], x: int, y: int)->list[list[int]]:
    candidates = []
    for i in range(y, len(rows)):
        for j in range(x+1, len(rows[0])):
            if(rows[i][j] == '#'):
                candidates.append([j, i])
    return candidates

def test_pair(rows: list[str], a: list[int], b: list[int])->bool:
    inverse_distance: list[int] = [b[1] - a[1], b[0] - a[0]]

    third_point: list[int] = [a[0] - inverse_distance[0], a[1] + inverse_distance[1]]
    if(third_point[0] < 0 or third_point[1] < 0):
        return False
    if(third_point[0] >= len(rows[0]) or third_point[1] >= len(rows)):
        return False
    if(rows[third_point[1]][third_point[0]] != '#'):
        return False

    fourth_point: list[int] = [b[0] - inverse_distance[0], b[1] + inverse_distance[1]]
    if(fourth_point[0] < 0 or fourth_point[1] < 0):
        return False
    if(fourth_point[0] >= len(rows[0]) or fourth_point[1] >= len(rows)):
        return False
    if(rows[fourth_point[1]][fourth_point[0]] != '#'):
        return False
    return True

file_path = Path(__file__).resolve().parent / 'input.txt'
rows = parse_input(file_path=file_path)
num_squares = count_squares(rows)
print(num_squares)
