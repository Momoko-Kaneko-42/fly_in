from collections import deque
from collections import heapq
from parse_map import MapData
from graph import build_graph

def find_path(map_data: MapData) -> list[str] | None:
    graph: dict[str, list[str]] = build_graph(map_data)
    start, goal = map_data.start, map_data.end

    queue:deque[str] = deque([start])
    came_from: dict[str, str | None] = {start: None}   # 「このマスにはどこから来たか」


    while queue:
        current = queue.popleft()
        if current == goal:
            break

    # graphの値はリストで帰るのでfor文で回し一つずつ取りだす
        for nxt in graph[current]:
            if nxt in came_from:
                continue
            came_from[nxt] = current
            queue.append(nxt)

    # goalに一度も着けなかったら
    if goal not in came_from:
        return None


    path: list[str] = []
    node: str | None = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path

def get_movement_cost(zone: Zone) -> int:
    if zone.zone_type == "restricted":
        return 2
    return 1

def find_paths(map_data: MapData) -> dict[int, list[str]] | None:
    # graphを作る
    graph: dict[str, list[str]] = build_graph(map_data)
    start, goal = map_data.start, map_data.end
    # distance(スタートからそのゾーンまでの現在の最小コストを記録する辞書)の初期化
    distance: dict[str, float] = {name: float('inf') for name in graph}
    distance[start] = 0

    # priority queueの初期化
    queue: list[tuple[int, str]] = [(0, start)]

    # came_fromの初期化
    came_from: dict[str, list[str] | None] = {start: None}

    # ダイクストラ法で最短経路を探索
    while queue:
        current_cost, current_zone = heapq.heappop(queue)
        if current_cost > distance[current_zone]:
            continue  # すでにより短い経路が見つかっている場合はスキップ
    
        if current_zone == goal:
            break

        for next_zone in graph[current_zone]:
            movement_cost = get_movement_cost(map_data.zones[next_zone])
            new_cost = current_cost + movement_cost
   

            if new_cost < distance[next_zone]:
                distance[next_zone] = new_cost
                came_from[next_zone] = current_zone
                heapq.heappush(queue, (new_cost, next_zone))

    # goalに一度も着けなかったら
    if goal not in came_from:
        return None 
    
# def find_paths(map_data: MapData) -> dict[int, list[str]] | None:
#     path = find_path(map_data)

#     if path is None:
#         return None

#     paths: dict[int, list[str]] = {}

#     for drone_id in range(1, map_data.nb_drones + 1):
#         paths[drone_id] = path.copy()

#     return paths

#     # paths[drone_id] = path.copy()これはそれぞれ独立したリストになる。いまの段階では全てのドローンが同じ経路を進むようにして、複数台の経路を管理するための入れ物pathsを作っている。
#     # 今後条件を加えてドローンごとの経路を作る。