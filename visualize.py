import sys
from main import get_map
from parse_map import parse_file, ParseError, MapData
from find_path import find_paths
from graph import is_reachable
from draw_map import draw_map
from run_drones import assign_paths

def visualize(map_data:MapData) -> None:
    all_paths: list[list[str]] = find_paths(map_data)
    paths: dict[int,list[str]] = assign_paths(all_paths, map_data.nb_drones)
    draw_map(map_data, paths)


def main() -> None:
    try:
        map_file: str = get_map(sys.argv)
        map_data = parse_file(map_file)
        if not is_reachable(map_data):
                print("Error: No path from start to goal.", file=sys.stderr)
                sys.exit(1)
        visualize(map_data)
    except ParseError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Error: cannot read file: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()