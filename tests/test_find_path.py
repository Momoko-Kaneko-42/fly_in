import pytest
from parse_map import MapData, ParseError, parse_file
from find_path import find_paths

# 最短経路が見つかる
def test_find_path(tmp_path):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 2\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )

    expected_paths = [
        ["start", "waypoint1", "waypoint2", "goal"]
    ]
        
    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_paths

# 同じ最短コストの経路が複数ある
def test_find_paths(tmp_path):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
    )
    expected_paths = [
        ["start", "junction", "path_a", "goal"],
        ["start", "junction", "path_b", "goal"]
    ]
        
    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_paths


# priority zoneが優先される
def test_priority_paths(tmp_path):
    map_file = tmp_path / "priority_path.txt"
    map_file.write_text(
        "nb_drones: 5\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: slow_path1 1 -1 [zone=restricted color=red]\n"
        "hub: slow_path2 2 -1 [color=red]\n"
        "hub: fast_junction 1 0 [zone=priority color=blue max_drones=2]\n"
        "hub: fast_path 2 0 [zone=priority color=blue]\n"
        "hub: normal_path1 1 1 [color=red]\n"
        "hub: normal_path2 2 1 [color=red]\n"
        "hub: merge_point 3 0 [color=yellow max_drones=3]\n"
        "end_hub: goal 4 0 [color=green]\n"
        "connection: start-slow_path1\n"
        "connection: start-fast_junction\n"
        "connection: start-normal_path1\n"
        "connection: slow_path1-slow_path2\n"
        "connection: slow_path2-merge_point\n"
        "connection: fast_junction-fast_path\n"
        "connection: fast_junction-normal_path2\n"
        "connection: fast_path-merge_point\n"
        "connection: normal_path1-normal_path2\n"
        "connection: normal_path2-merge_point\n"
        "connection: merge_point-goal [max_link_capacity=2]\n"
    )

    expected_paths = [
        ["start", "fast_junction", "fast_path", "merge_point", "goal"],
        ["start", "fast_junction", "normal_path2", "merge_point", "goal"],
        ["start", "normal_path1" ,"normal_path2", "merge_point", "goal"]
    ]
        
    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_paths



# restricted zoneのコストが反映される
def test_resticted_costs(tmp_path):
    map_file = tmp_path / "restricted_costs.txt"
    map_file.write_text(
        "nb_drones: 1\n"
        "start_hub: start 0 0\n"
        "end_hub: goal 4 0\n"
        "hub: A 1 1\n"
        "hub: B 2 1\n"
        "hub: C 3 1\n"
        "hub: R 2 0 [zone=restricted]\n"
        "connection: start-A\n"
        "connection: A-B\n"
        "connection: B-C\n"
        "connection: C-goal\n"
        "connection: start-R\n"
        "connection: R-goal\n"
    )
    expected_paths = [
        ["start", "R", "goal"]
    ]
        
    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_paths


# blocked zoneを避ける
def test_avoid_blocked_zone(tmp_path):
    map_file = tmp_path / "avoid_blocked_zone.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start  0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [zone=blocked color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
    )

    expected_paths = [
        ["start", "junction", "path_b", "goal"]
    ]
    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_paths
    

    
# ゴールに到達できない
def test_not_to_goal(tmp_path):
    map_file = tmp_path / "not_to_goal.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: A 1 0 [color=yellow max_drones=2]\n"
        "hub: B 2 0 [color=blue]\n"
        "hub: block 2 1 [zone=blocked color=red]\n"
        "hub: C 3 1 [color=blue]\n"
        "end_hub: goal 4 0 [color=red]\n"
        "connection: start-A [max_link_capacity=2]\n"
        "connection: A-B\n"
        "connection: B-block\n"
        "connection: block-C\n"
        "connection: C-goal\n"
        )
    
    map_data = parse_file(str(map_file))
    # with pytest.raises(ParseError):
    #     find_paths(map_data)
    paths = find_paths(map_data)
    assert paths is None


# 循環する接続がある
def test_circular_map1(tmp_path):
    map_file = tmp_path / "circular_map1.txt"
    map_file.write_text(
        "nb_drones: 1\n"
        "start_hub: start 0 0\n"
        "end_hub: goal 3 0\n"
        "hub: A 1 1\n"
        "hub: B 1 -1\n"
        "connection: start-A\n"
        "connection: A-B\n"
        "connection: B-start\n"
        "connection: A-goal\n"
    )

    expected_path = [
        ["start", "A", "goal"]
    ]

    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_path


def test_circular_map2(tmp_path):
    map_file = tmp_path / "circular_map2.txt"
    map_file.write_text(
        "nb_drones: 1\n"
        "start_hub: start 0 0\n"
        "end_hub:  goal 4 0\n"
        "hub: A 1 0\n"
        "hub: B 2 1\n"
        "hub: C 2 -1\n"
        "hub: D 3 0 \n"
        "connection: start-A\n"
        "connection: A-B\n"
        "connection: A-C\n"
        "connection: B-C\n"
        "connection: A-D\n"
        "connection: D-goal\n"
    )

    expected_path = [
        ["start", "A", "D", "goal"]
    ]

    map_data: MapData = parse_file(str(map_file))
    all_paths: list[list[str]] = find_paths(map_data)
    assert all_paths == expected_path
