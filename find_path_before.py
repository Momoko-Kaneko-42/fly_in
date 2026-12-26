# def find_path(map_data: MapData) -> list[str] | None:
#     '''
#     Find a path from the start zone to the goal zone using BFS.
#     If a path exists, return the list of zones in the path.
#     If no path exists, return None.

#     Parameters:
#     map_data (MapData): The map data containing zones and their connections.
#     '''
#     graph: dict[str, list[str]] = build_graph(map_data)
#     start, goal = map_data.start, map_data.end

#     queue:deque[str] = deque([start])
#     came_from: dict[str, str | None] = {start: None}   # Where each zone came from to reconstruct the path


#     while queue:
#         current = queue.popleft()
#         if current == goal:
#             break

#     # graphの値はリストで帰るのでfor文で回し一つずつ取りだす
#     # Since the graph values are returned as a list, 
#     # use a for loop to iterate through them and extract them one by one.
#         for nxt in graph[current]:
#             if nxt in came_from:
#                 continue
#             came_from[nxt] = current
#             queue.append(nxt)

#     if goal not in came_from:
#         return None


#     path: list[str] = []
#     node: str | None = goal
#     while node is not None:
#         path.append(node)
#         node = came_from[node]
#     path.reverse()
#     return path


# 複数のデータを作ってみる練習（だから、ただのコピー）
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