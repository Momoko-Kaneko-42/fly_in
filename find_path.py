from collections import deque
import heapq
from parse_map import MapData, Zone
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

def find_paths(map_data: MapData) -> dict[int,list[str]] | None:
    # graphを作る
    graph: dict[str, list[str]] = build_graph(map_data)
    start, goal = map_data.start, map_data.end
    # distance(スタートからそのゾーンまでの現在の最小コストを記録する辞書)の初期化
    distance: dict[str, float] = {name: float('inf') for name in graph}
    distance[start] = 0

    # priority queueの初期化
    queue: list[tuple[int, str]] = [(0, start)]

    # came_fromの初期化
    came_from: dict[str, list[str]] = {name: [] for name in graph}

    # ダイクストラ法で最短経路を探索
    while queue:
        current_cost, current_zone = heapq.heappop(queue)
        
        # goalまでの最短コストより大きくなったところで終了
        if current_cost > distance[goal]:
            break

        if current_cost > distance[current_zone]:
            continue  # すでにより短い経路が見つかっている場合はスキップ
    
        # goalに到達し、ゴールまでのコストと今のコストが同じであれば？探索ループを終了
        if current_zone == goal and current_cost == distance[goal]:
            break

        for next_zone in graph[current_zone]:
            movement_cost = get_movement_cost(map_data.zones[next_zone])
            new_cost = current_cost + movement_cost
   
            # 今までより小さいコストで到達できたら新しい親に置き換える
            if new_cost < distance[next_zone]:
                distance[next_zone] = new_cost
                came_from[next_zone] = [current_zone]
                heapq.heappush(queue, (new_cost, next_zone))
            # 今までと同じコストで到達できたら、新しい親を追加する
            elif new_cost == distance[next_zone]:
                came_from[next_zone].append(current_zone)
    
    
    # goalに一度も着けなかったら関数そのものを終了する。
    if distance[goal] == float('inf'):
        return None

    # goalまでの最短経路を復元する
    # all_paths: dict[int, list[str] | None ] = {}
    all_paths: list[list[str]] =  []
    def build_paths(node: str, path: list[str]) -> None:
        path.append(node)
        
        if node == start:
            # drone_id = len(all_paths) + 1
            # all_paths[drone_id] = path[::-1]
            all_paths.append(path[::-1])
        else:
            for parent in came_from[node]:
                build_paths(parent, path)

        path.pop()

    build_paths(goal, [])

    print(f"all_paths: {all_paths}")  # デバッグ用に追加
    return all_paths