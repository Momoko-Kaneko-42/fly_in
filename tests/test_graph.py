import pytest
from parse_map import parse_file, MapData, ParseError
from graph import build_graph, is_reachable

def test_normal_connections(tmp_path):
    map_file = tmp_path / "correct_connections.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start  0 0 [color=green]\n"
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

    expected_graph = {
    "start": ["junction"],
    "junction": ["start", "path_a", "path_b"],
    "path_a": ["junction", "goal"],
    "path_b": ["junction", "goal"],
    "goal": ["path_a", "path_b"],
}
    map_data = parse_file(str(map_file))
    graph = build_graph(map_data)
    assert graph == expected_graph

def test_avoid_blocked_zone(tmp_path):
    map_file = tmp_path / "correct_connections.txt"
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

    expected_graph = {
    "start": ["junction"],
    "junction": ["start", "path_b"],
    "path_a": [],
    "path_b": ["junction", "goal"],
    "goal": ["path_b"],
}
    map_data = parse_file(str(map_file))
    graph = build_graph(map_data)
    assert graph == expected_graph


def test_lonely_zone(tmp_path):
    map_file = tmp_path / "correct_connections.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start  0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [zone=blocked color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        "hub: lonely 5 -2 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        )

    expected_graph = {
    "start": ["junction"],
    "junction": ["start", "path_b"],
    "path_a": [],
    "path_b": ["junction", "goal"],
    "lonely": [],
    "goal": ["path_b"],
}
    map_data = parse_file(str(map_file))
    graph = build_graph(map_data)
    assert graph == expected_graph
