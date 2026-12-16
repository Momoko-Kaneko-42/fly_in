import sys
from parse_map import ParseError, parse_file
from graph import build_graph, is_reachable
from find_path import find_path, find_paths
from run_single_drone import run_single_drone
from run_drones import init_positions, init_zone_counts,init_moving,init_link_counts, run_drones

def  main() -> None:
    try:
        map_data = parse_file("/Users/kanekomomoko/42/Cursus/fly_in_test/maps/medium/03_priority_puzzle.txt")
        graph = build_graph(map_data)
        turn_outputs: list[list[str]] = run_drones(map_data)
        total_turns:int = len(turn_outputs)
        print(f"Total turns: {total_turns}")
    except ParseError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:  # ファイルが無い、読めない、など
        print(f"Error: cannot read file: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
