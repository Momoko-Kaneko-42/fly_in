from parse_map import MapData
from graph import build_graph
from find_path import find_paths, find_path

# positionsを初期化。
def init_positions(paths: dict[int, list[str]]) -> dict[int, int]:
    positions: dict[int, int] = {}

    for drone_id in paths:
        positions[drone_id] = 0

    return positions

# zone_countを初期化
def init_zone_counts(paths: dict[int, list[str]], map_data: MapData) -> dict[int, int]:
    zone_counts: dict[str, int] = {}
    for zone_name in map_data.zones:
        zone_counts[zone_name] = 0

    zone_counts[map_data.start] = map_data.nb_drones

    return zone_counts

# movingを初期化
def init_moving(paths: dict[int, list[str]]) -> dict[int, int]:
    moving: dict[int, int] = {}

    for drone_id in paths:
        moving[drone_id] = 0

    return moving

# link_countsを初期化
def init_link_counts(map_data: MapData) -> dict[tuple[str, str], int]:
    link_counts: dict[tuple[str, str], int] = {}
    
    for connection in map_data.connections:
        link = tuple(sorted((connection.zone_a, connection.zone_b)))
        link_counts[link] = 0

    return link_counts

# (zone_a, zone_b)の接続路の最大容量を取得する関数
def get_link_capacity(zone_a: str, zone_b: str, map_data: MapData) -> int | None:
    for connection in map_data.connections:
        if (connection.zone_a == zone_a and connection.zone_b == zone_b) or (connection.zone_a == zone_b and connection.zone_b == zone_a):
            return connection.max_link_capacity
    return None


def start_move(
    positions: dict[int, int],
    zone_counts: dict[str, int],
    moving: dict[int, int],
    link_counts: dict[tuple[str, str], int],
    drone_id: int,
    paths: dict[int, list[str]],
    map_data: MapData,
    turn_output: list[str]
):
# そのドローンがすでに移動中ではないこと
# すでに経路の最後のゾーンに到着していないこと
    if moving[drone_id] > 0 or positions[drone_id] >= len(paths[drone_id]) - 1:
        return
    # 移動可能か確認
    # 現在地と次の移動先の情報を取得
    current_zone = paths[drone_id][positions[drone_id]]
    next_zone = paths[drone_id][positions[drone_id] + 1]

    # print(
    # f"DEBUG: {next_zone}, "
    # f"type={map_data.zones[next_zone].zone_type}"
    # )

    # pathの次のゾーンの空き容量をみる
    capacity = map_data.zones[next_zone].max_drones
    link = tuple(sorted((current_zone, next_zone)))
    link_capacity = get_link_capacity(current_zone, next_zone, map_data)
    if link_capacity is None:
        return  # 接続路が存在しない場合は移動できない

    if capacity is None or zone_counts[next_zone] < capacity:
        if link_counts[link] < link_capacity:
            # 移動可能
            # ゾーンと接続路を予約
            zone_counts[current_zone] -= 1
            zone_counts[next_zone] += 1
            link_counts[link] += 1
            # movingを更新
            if map_data.zones[next_zone].zone_type == "restricted":
                moving[drone_id] = 1  # 制限区域に入る場合は2ターンかかる
                turn_output.append(f"D{drone_id}-{current_zone}-{next_zone}")
            else:
                # 通常ゾーンはこのターン中に到着
                positions[drone_id] += 1
                link_counts[link] -= 1  # 接続路の使用を解除
                turn_output.append(f"D{drone_id}-{next_zone}")

    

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


def run_drones(path: list[str], map_data: MapData) -> None:
    # find_pathsを使って、各ドローンの移動経路を取得
    paths = find_paths(map_data)
    if paths is None:
        print("No paths found for the drones.")
        return

    # シミュレーションに必要なデータを初期化。
    # positions = {i: 0 for i in range(1, map_data.nb_drones + 1)}
    positions = init_positions(paths)
    zone_counts = init_zone_counts(paths, map_data)
    moving = init_moving(paths)
    link_counts = init_link_counts(map_data)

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
                positions, zone_counts, moving,
                link_counts, drone_id, paths, map_data, turn_output        
                )

        # 1 
        # for drone_id in range(1, map_data.nb_drones + 1):
        #     if moving[drone_id] == 0:
        #     #移動開始処理
        #         start_move(
        #             positions, zone_counts, moving,
        #             link_counts, drone_id, paths, map_data,turn_output
        #         )
            
        #     else:
        #     # 移動中の処理と到着判定
        #         finish_move(
        #             positions, moving, link_counts,
        #             drone_id, paths, turn_output
        #         )
        # そのターンの移動を1行にまとめる
        print(" ".join(turn_output))
        # print("positions:", positions)
        # print("moving:", moving)
        # print("zone_counts:", zone_counts)

    # goal_index = len(path) - 1
    # turns: list[str] = []

    # # goal到達前の間
    # while any(p < goal_index for p in positions.values()):
    #     moves: list[str] = []
    #     # D1から順に取り出す↓
    #     for drone_id in positions:
    #         if positions[drone_id] == goal_index:
    #             continue  # もうゴールにいる
    #         next_zone = path[positions[drone_id] + 1]
    #         # ここを書く：next_zone に空きがあれば
    #         #「ここを書く」のヒント
    #         # 次のゾーンの空き確認には、2つのことが必要です。

    #         # 次のゾーンにいる台数：positions.values() の中で、path 上の次の位置と同じ値を数える
    #         # ゾーンの定員：map_data.zones[next_zone].max_drones（None なら、無条件で空きあり）
    #         # count = sum(1 for p in positions.values() if p == positions[drone_id] + 1)
    #         #   positions[drone_id] += 1
    #         #   moves.append(f"D{drone_id}-{next_zone}")
    #     turns.append(" ".join(moves))

    # return turns