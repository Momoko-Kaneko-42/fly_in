import sys
from parse_map import ParseError, parse_file, MapData
from graph import is_reachable
from run_drones import run_drones

def get_map(args_lst:list[str]) -> str:
    if (len(args_lst) != 2):
        print(" No map_file provided!", file=sys.stderr)
        sys.exit(1)

    return args_lst[1]


def  main() -> None:
    try:
        map_file:str = get_map(sys.argv)
        map_data: MapData = parse_file(map_file)
        if not is_reachable(map_data):
            print("Error: No path from start to goal.", file=sys.stderr)
            sys.exit(1)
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
