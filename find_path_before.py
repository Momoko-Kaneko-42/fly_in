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