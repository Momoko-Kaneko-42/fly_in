from parse_map import MapData
from find_path import find_paths
from display import colorize, display_turn

# initialize positions
def init_positions(map_data: MapData) -> dict[int, int]:
    positions: dict[int, int] = {}
    
    for drone_id in range(1, map_data.nb_drones + 1):
        positions[drone_id] = 0

    return positions

# initialize zone_count
def init_zone_counts(map_data: MapData) -> dict[str, int]:
    zone_counts: dict[str, int] = {}
    for zone_name in map_data.zones:
        zone_counts[zone_name] = 0

    zone_counts[map_data.start] = map_data.nb_drones

    return zone_counts

# initialize moving
def init_moving(map_data: MapData) -> dict[int, int]:
    moving: dict[int, int] = {}

    for drone_id in range(1, map_data.nb_drones + 1):
        moving[drone_id] = 0

    return moving

# initialize link_counts
def init_link_counts(map_data: MapData) -> dict[tuple[str, str], int]:
    link_counts: dict[tuple[str, str], int] = {}
    
    for connection in map_data.connections:
        link = tuple(sorted((connection.zone_a, connection.zone_b)))
        link_counts[link] = 0

    return link_counts

# initialize departure_resevations
def init_departure_reservations(map_data: MapData) -> dict[str, int]:
    departure_reservations: dict[str,int] = {}

    for zone_name in map_data.zones.name:
        departure_reservations[zone_name] = 0

    return departure_reservations


# get max_link_capacity(zone_a, zone_b)
def get_link_capacity(zone_a: str, zone_b: str, map_data: MapData) -> int | None:
    for connection in map_data.connections:
        if (connection.zone_a == zone_a and connection.zone_b == zone_b) or (connection.zone_a == zone_b and connection.zone_b == zone_a):
            return connection.max_link_capacity
    return None


def can_leave_zone(
    d1_id: int,
    paths: dict[int, list[str]],
    positions: dict[int, int],
    zone_counts: dict[str, int],
    map_data: MapData,
) -> bool:

    current_index = positions[d1_id]

    if current_index >= len(paths[d1_id]) - 1:
        return False

    next_zone = paths[d1_id][current_index + 1]

    capacity = map_data.zones[next_zone].max_drones

    if capacity is None or zone_counts[next_zone] < capacity:
        return True

    return False


def start_move(
    positions: dict[int, int],
    zone_counts: dict[str, int],
    moving: dict[int, int],
    link_counts: dict[tuple[str, str], int],
    drone_id: int,
    paths: dict[int, list[str]],
    map_data: MapData,
    turn_output: list[str],
    departure_reservations: dict[str, int]
):
# そのドローンがすでに移動中ではないこと
# すでに経路の最後のゾーンに到着していないこと
    if moving[drone_id] > 0 or positions[drone_id] >= len(paths[drone_id]) - 1:
        return
    # 移動可能か確認
    # 現在地と次の移動先の情報を取得
    current_zone = paths[drone_id][positions[drone_id]]
    next_zone = paths[drone_id][positions[drone_id] + 1]

    # pathの次のゾーンの空き容量をみる
    capacity = map_data.zones[next_zone].max_drones
    link = tuple(sorted((current_zone, next_zone)))
    link_capacity = get_link_capacity(current_zone, next_zone, map_data)

    # 移動先にいるドローンをさがす
    for other_id, position in positions.items():
        if moving[other_id] > 0:
            continue  # 移動中のドローンは無視
        
        other_drone_current_zone = paths[other_id][position]

        if other_drone_current_zone == next_zone:
            can_leave: bool = can_leave_zone(
                other_id,
                paths,
                positions,
                map_data
            )
            if can_leave is True:
                departure_reservations[next_zone] = (
                    departure_reservations.get(next_zone, 0) + 1
                )
            # ↑まだ確定させないこと27/01/01↑
    if link_capacity is None:
        return  # 接続路が存在しない場合は移動できない

    if capacity is None:
        available_capacity = None
    else:
        available_capacity = (
            capacity
            - zone_counts[next_zone]
            + departure_reservations.get(next_zone, 0)
        )
    
    # 27/01/01 まだ接続路の容量チェックは未実装なので、available_capacityがokでも、進めない場合がある。
    # 進めない場合に、予約を取り消す処理がまだない
    # if capacity is None or zone_counts[next_zone] < capacity:
    if capacity is None or available_capacity >= 1: 
        if link_counts[link] < link_capacity:
            # 移動可能
            # ゾーンと接続路を予約
            zone_counts[current_zone] -= 1
            zone_counts[next_zone] += 1
            link_counts[link] += 1

            # movingを更新
            if map_data.zones[next_zone].zone_type == "restricted":
                # print("START", drone_id, current_zone, next_zone, moving[drone_id], positions[drone_id])
                moving[drone_id] = 1  # 制限区域に入る場合は2ターンかかる
                # print("AFTER START", drone_id, moving[drone_id])
                turn_output.append(f"D{drone_id}-{current_zone}-{next_zone}")
                # print("TURN OUTPUT AFTER RESTRICTED", turn_output)
            else:
                # 通常ゾーンはこのターン中に到着
                positions[drone_id] += 1
                link_counts[link] -= 1  # 接続路の使用を解除
                turn_output.append(f"D{drone_id}-{next_zone}")
    else:
        # 移動できない場合は、予約を取り消す
        if departure_reservations.get(next_zone, 0) > 0:
            departure_reservations[next_zone] -= 1
        
    

def finish_move(
    positions: dict[int, int],
    moving: dict[int, int],
    link_counts: dict[tuple[str, str], int],
    drone_id: int,
    paths: dict[int, list[str]],
    turn_output: list[str]
):
    
    # 移動中でなければ何もしない
    if moving[drone_id] == 0:
        return 

    # movingを更新
    moving[drone_id] -= 1


    # まだ移動中なら、ここで終了
    if moving[drone_id] > 0:
        return

    # 移動完了してから、現在地と次のゾーンを取得
    if positions[drone_id] < len(paths[drone_id]) - 1:
        current_zone = paths[drone_id][positions[drone_id]]
        next_zone = paths[drone_id][positions[drone_id] + 1]
    
        # positionsを更新
        positions[drone_id] += 1

        # 接続路を解放
        link_counts[tuple(sorted((current_zone, next_zone)))] -= 1

    turn_output.append(f"D{drone_id}-{next_zone}")


def assign_paths(
    all_paths: list[list[str]], nb_drones: int
) -> dict[int, list[str]]:
    paths: dict[int, list[str]] = {}
    for drone_id in range(1, nb_drones + 1):
        path_index = (drone_id - 1) % len(all_paths)  # 経路のインデックスを計算
        paths[drone_id] = all_paths[path_index]
        # 経路が見つからなかった場合は空のリストを割り当てなくていいのかな？
    return paths


def run_drones(map_data: MapData) -> list[list[str]]:
    # find_pathsを使って、各ドローンの移動経路を取得
    all_paths = find_paths(map_data)
    if all_paths is None:
        print("No paths found for the drones.")
        return

    paths = assign_paths(all_paths, map_data.nb_drones)
    turn_outputs: list[list[str]] = []

    # シミュレーションに必要なデータを初期化。
    # positions = {i: 0 for i in range(1, map_data.nb_drones + 1)}
    positions = init_positions(map_data)
    zone_counts = init_zone_counts(map_data)
    moving = init_moving(map_data)
    link_counts = init_link_counts(map_data)
    departure_reservavtions = init_departure_reservations(map_data)

    # １度に全てのドローンを動かす。ループ
    while any(
        pos < len(paths[drone_id]) - 1
        for drone_id, pos in positions.items()
    ):

        not_moving = [
            drone_id 
            for drone_id in range(1, map_data.nb_drones + 1)
                if moving[drone_id] == 0
            ]

        turn_output: list[str] = []

        # １ターン分
        # ① 移動中のドローンを全て処理
        for drone_id in range(1, map_data.nb_drones + 1):
            if moving[drone_id] > 0:
                finish_move(
                    positions, moving, link_counts,
                    drone_id, paths, turn_output
                )

        # ② 移動していないドローンの移動を開始
        for drone_id in range(1, map_data.nb_drones + 1):
            if drone_id in not_moving:
                start_move(
                    positions, 
                    zone_counts, 
                    moving,
                    link_counts, 
                    drone_id, 
                    paths, 
                    map_data, 
                    turn_output,
                    departure_reservavtions,        
                )

        turn_outputs.append(turn_output)
        # そのターンの移動を1行にまとめる
        # print(" ".join(turn_output))
        display_turn(turn_output, map_data.zones)

    return turn_outputs