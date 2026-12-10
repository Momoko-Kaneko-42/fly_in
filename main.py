import sys
from parse_map import ParseError, parse_file
from graph import build_graph, is_reachable
from find_path import find_path, find_paths
from run_single_drone import run_single_drone
from run_drones import init_positions, init_zone_counts,init_moving,init_link_counts, run_drones

def  main() -> None:
    try:
        map_data = parse_file("linear_path.txt")
        graph = build_graph(map_data)
        path = find_path(map_data)
        paths = find_paths(map_data)
        # positions = init_positions(paths)
        # zone_counts = init_zone_counts(paths, map_data)
        # moving = init_moving(paths)
        # link_counts = init_link_counts(map_data)
        run_drones(path, map_data)
    except ParseError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:  # ファイルが無い、読めない、など
        print(f"Error: cannot read file: {e}", file=sys.stderr)
        sys.exit(1)


    # print(map_data)
    # print()
    # print(graph)
    # print()
    # if path is None:
    #     print("Error: no path from start to goal", file=sys.stderr)
    #     sys.exit(1)
    # print(path)
    # print()
    # print(paths)
    # print()

    # for line in run_single_drone(path, map_data):
    #     print(line)
    # print(is_reachable(map_data))

if __name__ == "__main__":
    main()
