from pathlib import Path
from functools import cmp_to_key

waypoint_map: dict = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
        }

def parse_input(file_path: Path)->str:
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip()
        return content

def get_route_distance(route: str)->int:
    current_waypoint = 'r'
    distance = 0
    for i in range(len(route)):
        destination = route[i]
        distance = distance + calc_path_distance(current_waypoint, destination)
        current_waypoint = destination
    return distance


def calc_path_distance(start: str, end: str)->int:
    start_pos = waypoint_map[start]
    end_pos = waypoint_map[end]
    return end_pos - start_pos if start_pos < end_pos else (len(waypoint_map) - start_pos) + end_pos

def compare_waypoints(a: str, b: str)->int:
    compare_map: dict = {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }
    return 1 if compare_map[a] < compare_map[b] else -1

def make_longest_path(route: str)->str:
    return "".join(sorted(route, key=cmp_to_key(compare_waypoints)))


file_path = Path(__file__).resolve().parent / 'input.txt'
route = parse_input(file_path=file_path)
optimized_route = make_longest_path(route)
print(get_route_distance(optimized_route))
