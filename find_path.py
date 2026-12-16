from collections import deque
import heapq
from parse_map import MapData, Zone
from graph import build_graph

def find_path(map_data: MapData) -> list[str] | None:
    '''
    Find a path from the start zone to the goal zone using BFS.
    If a path exists, return the list of zones in the path.
    If no path exists, return None.

    Parameters:
    map_data (MapData): The map data containing zones and their connections.
    '''
    graph: dict[str, list[str]] = build_graph(map_data)
    start, goal = map_data.start, map_data.end

    queue:deque[str] = deque([start])
    came_from: dict[str, str | None] = {start: None}   # Where each zone came from to reconstruct the path


    while queue:
        current = queue.popleft()
        if current == goal:
            break

    # graphの値はリストで帰るのでfor文で回し一つずつ取りだす
    # Since the graph values are returned as a list, 
    # use a for loop to iterate through them and extract them one by one.
        for nxt in graph[current]:
            if nxt in came_from:
                continue
            came_from[nxt] = current
            queue.append(nxt)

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
    '''
    Calculate the movement cost for a given zone.
    
    Parameters:
    zone (Zone): The zone for which to calculate the movement cost.

    Returns:
    int: The movement cost for the zone.
    '''
    if zone.zone_type == "restricted":
        return 2
    return 1

def find_paths(map_data: MapData) -> list[list[str]] | None:
    '''
    Find all paths from the start zone to the goal zone using Dijkstra's algorithm.
    If paths exist, return a dictionary of paths with their corresponding drone IDs.
    If no paths exist, return None.

    Parameters:
    map_data (MapData): The map data containing zones and their connections. 
    '''
    # making graphs
    graph: dict[str, list[str]] = build_graph(map_data)
    start, goal = map_data.start, map_data.end
    # initializing distance
    distance: dict[str, float] = {name: float('inf') for name in graph}
    distance[start] = 0

    # initializing priority queue
    queue: list[tuple[int, str]] = [(0, start)]

    # initializing came_from
    came_from: dict[str, list[str]] = {name: [] for name in graph}

    # searching for the shortest path using Dijkstra's algorithm
    while queue:
        current_cost, current_zone = heapq.heappop(queue)
        
        # Terminate when it exceeds the minimum cost to the goal.
        # goalまでの最短コストより大きくなったところで終了
        if current_cost > distance[goal]:
            break

        if current_cost > distance[current_zone]:
            continue  # Skip if a shorter path has already been found
    
        # Terminate the search loop 
        # if the goal is reached and the cost to the goal equals the current cost.
        if current_zone == goal and current_cost == distance[goal]:
            break

        for next_zone in graph[current_zone]:
            movement_cost = get_movement_cost(map_data.zones[next_zone])
            new_cost = current_cost + movement_cost
   
            # If a lower cost is achieved than before, replace it with the new parent.
            if new_cost < distance[next_zone]:
                distance[next_zone] = new_cost
                came_from[next_zone] = [current_zone]
                heapq.heappush(queue, (new_cost, next_zone))
            # If the same cost is achieved as before, add the new parent.
            elif new_cost == distance[next_zone]:
                came_from[next_zone].append(current_zone)
    
    
    # If it never reaches the goal, terminate the function.
    if distance[goal] == float('inf'):
        return None

    # reconstruct the shortest path to the goal
    all_paths: list[list[str]] =  []
    def build_paths(node: str, path: list[str]) -> None:
        path.append(node)
        
        if node == start:
            all_paths.append(path[::-1])
        else:
            for parent in came_from[node]:
                build_paths(parent, path)

        path.pop()

    build_paths(goal, [])

    return all_paths