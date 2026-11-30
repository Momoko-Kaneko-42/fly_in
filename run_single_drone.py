from parse_map import MapData

def run_single_drone(path: list[str], map_data:MapData) -> list[str]:
    drone_id = 1
    turns: list[str] = []
    for prev, zone in zip(path,path[1:]):
        if map_data.zones[zone].zone_type == "restricted":
            turns.append(f"D{drone_id}-{prev}-{zone}")
        turns.append(f"D{drone_id}-{zone}")
    return turns