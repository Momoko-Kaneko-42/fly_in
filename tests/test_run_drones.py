import pytest
import re
from parse_map import MapData, ParseError, parse_file
from find_path import find_paths
from run_drones import run_drones
from display import display_turn

# 一台のドローン
def test_run_single_drone(tmp_path):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 1\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )

    expected_outputs = [
        ["D1-waypoint1"],
        ["D1-waypoint2"],
        ["D1-goal"]
    ]
            
    map_data: MapData = parse_file(str(map_file))
    turn_outputs: list[list[str]] = run_drones(map_data)
    assert turn_outputs == expected_outputs
    assert len(turn_outputs) == 3


def test_run_single_drone_output(tmp_path, capsys):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 1\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )
    
    map_data: MapData = parse_file(str(map_file))
    run_drones(map_data)
    captured = capsys.readouterr()
    output = re.sub(r"\x1b\[[0-9;]*m", "", captured.out)
        
    print(repr(captured.out))
    assert "D1-waypoint1" in output
    assert "D1-waypoint2" in output
    assert "D1-goal" in output


# 複数台のドローン
def test_run_drones(tmp_path):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 5\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )

    expected_outputs = [
        ["D1-waypoint1"],
        ["D1-waypoint2", "D2-waypoint1"],
        ["D1-goal", "D2-waypoint2", "D3-waypoint1"],
        ["D2-goal", "D3-waypoint2", "D4-waypoint1"],
        ["D3-goal", "D4-waypoint2", "D5-waypoint1"],
        ["D4-goal", "D5-waypoint2"],
        ["D5-goal"]
    ]
            
    map_data: MapData = parse_file(str(map_file))
    turn_outputs: list[list[str]] = run_drones(map_data)
    assert turn_outputs == expected_outputs
    assert len(turn_outputs) == 7


def test_run_drones_output(tmp_path, capsys):
    map_file = tmp_path / "simple.txt"
    map_file.write_text(
        "nb_drones: 5\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )
    
    expected_outputs = [
        ["D1-waypoint1"],
        ["D1-waypoint2", "D2-waypoint1"],
        ["D1-goal", "D2-waypoint2", "D3-waypoint1"],
        ["D2-goal", "D3-waypoint2", "D4-waypoint1"],
        ["D3-goal", "D4-waypoint2", "D5-waypoint1"],
        ["D4-goal", "D5-waypoint2"],
        ["D5-goal"]
    ]
    
    map_data: MapData = parse_file(str(map_file))
    run_drones(map_data)
    captured = capsys.readouterr()
    output = re.sub(r"\x1b\[[0-9;]*m", "", captured.out)

    actual_outputs = [
        line.split()
        for line in output.splitlines()
    ]
    assert actual_outputs == expected_outputs



# zone_capacity
def test_zone_capacity(tmp_path, capsys):
    map_file = tmp_path / "check_zone_capacity.txt"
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

    expected_outputs = [
        ["D1-waypoint1"],
        ["D1-waypoint2", "D2-waypoint1"],
        ["D1-goal", "D2-waypoint2"],
        ["D2-goal"]
    ]

    map_data: MapData = parse_file(str(map_file))
    run_drones(map_data)
    captured = capsys.readouterr()
    output = re.sub(r"\x1b\[[0-9;]*m", "", captured.out)
    actual_outputs = [
        line.split()
        for line in output.splitlines()
    ]
    assert actual_outputs == expected_outputs


def test_restricted_zone_capacity(tmp_path, capsys):
    map_file = tmp_path / "restricted_zone_capacity.txt"
    map_file.write_text(
        "nb_drones: 2\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: waypoint1 1 0 [color=blue]\n"
        "hub: waypoint2 2 0 [zone=restricted color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-waypoint1\n"
        "connection: waypoint1-waypoint2\n"
        "connection: waypoint2-goal\n"
    )

    expected_outputs = [
        ["D1-waypoint1"],
        ["D1-waypoint1-waypoint2", "D2-waypoint1"],
        ["D1-waypoint2", "D2-waypoint1-waypoint2"],
        ["D1-goal", "D2-waypoint2"],
        ["D2-goal"]
    ]

    map_data: MapData = parse_file(str(map_file))

    run_drones(map_data)
    captured = capsys.readouterr()
    output = re.sub(r"\x1b\[[0-9;]*m", "", captured.out)
    actual_outputs = [
        line.split()
        for line in output.splitlines()
    ]
    assert actual_outputs == expected_outputs
# link_capacity
# restricted zoneの移動時間を正しく表示できているか
# 複数台が同時に到着するケース
# 到着できないケースに対応できているか