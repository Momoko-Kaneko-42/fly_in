from parse_map import MapData

def run_drones(path: list[str], map_data: MapData) -> list[str]:
    positions = {i: 0 for i in range(1, map_data.nb_drones + 1)}
    goal_index = len(path) - 1
    turns: list[str] = []

    # goal到達前の間
    while any(p < goal_index for p in positions.values()):
        moves: list[str] = []
        # D1から順に取り出す↓
        for drone_id in positions:
            if positions[drone_id] == goal_index:
                continue  # もうゴールにいる
            next_zone = path[positions[drone_id] + 1]
            # ここを書く：next_zone に空きがあれば
            #「ここを書く」のヒント
            # 次のゾーンの空き確認には、2つのことが必要です。

            # 次のゾーンにいる台数：positions.values() の中で、path 上の次の位置と同じ値を数える
            # ゾーンの定員：map_data.zones[next_zone].max_drones（None なら、無条件で空きあり）
            # count = sum(1 for p in positions.values() if p == positions[drone_id] + 1)
            #   positions[drone_id] += 1
            #   moves.append(f"D{drone_id}-{next_zone}")
        turns.append(" ".join(moves))

    return turns