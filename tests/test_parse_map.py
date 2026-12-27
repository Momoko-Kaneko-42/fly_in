import pytest
from parse_map import parse_file, MapData, ParseError

def test_parse_file(tmp_path):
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
    map_data: MapData = parse_file(str(map_file))
    assert map_data.nb_drones == 4
    assert map_data.start == "start"
    assert map_data.end == "goal"

    assert "start" in map_data.zones
    assert "junction" in map_data.zones
    assert "path_a" in map_data.zones
    assert "path_b" in map_data.zones
    assert "goal" in map_data.zones

    assert len(map_data.connections) == 5

    assert map_data.zones["junction"].max_drones == 2
    assert map_data.zones["start"].color == "green"
    assert map_data.zones["goal"].color == "red"
    assert map_data.connections[0].max_link_capacity == 2


# startが存在しないマップを読み込ませたときParseError
def test_missing_start(tmp_path):
    map_file = tmp_path / "missing_start.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        # "start_hub: start 0 0 [color=green]\n"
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
    with pytest.raises(ParseError):
        parse_file(str(map_file))

# goalが存在しないマップを読み込ませたときParseError
def test_missing_goal(tmp_path):
    map_file = tmp_path / "missing_goal.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        # "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))



# 異なるゾーンに同じ座標が振られていたらParseError
def test_duplicate_coordinates(tmp_path):
    map_file = tmp_path / "duplicate_coordinates.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2 1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
    )

    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 座標が整数でない.
def test_no_int_coordinates(tmp_path):
    map_file = tmp_path / "no_int_coordinates.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction A1c 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
    )

    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 座標が小数
def test_no_int_coordinates(tmp_path):
    map_file = tmp_path / "no_int_coordinates.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2.3 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
    )

    with pytest.raises(ParseError):
        parse_file(str(map_file))



# 座標がない(片方だけ)
def test_without_coordinates(tmp_path):
    map_file = tmp_path / "incorrect_coords.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start  0   [color=green]\n"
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
    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 座標がない
def test_no_coordinates(tmp_path):
    map_file = tmp_path / "no_coords.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start     [color=green]\n"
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
    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 座標の数が多い
def test_too_many_coordinates(tmp_path):
    map_file = tmp_path / "incorrect_coords.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start  0 0 3  [color=green]\n"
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
    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 重複したゾーン名
def test_duplicate_zone(tmp_path):
    map_file = tmp_path / "missing_start.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_a 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: path_a-goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))



# 不正な接続先(存在しないゾーン名)
def test_unknown_zone_name(tmp_path):
    map_file = tmp_path / "unknown_zone_name.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_a 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        "connection: start-unknown\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))

# 自分自身への接続
def test_connect_to_myself(tmp_path):
    map_file = tmp_path / "connect_to_myself.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_b 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-start[max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 接続先の記述不足
def test_insufficient_description1(tmp_path):
    map_file = tmp_path / "insufficient_description1.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_a 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: -goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))


def test_insufficient_description2(tmp_path):
    map_file = tmp_path / "insufficient_description2.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_a 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start- [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))


# 同じ接続の重複
def test_duplicate_connections(tmp_path):
    map_file = tmp_path / "duplicate_connections.txt"
    map_file.write_text(
        "nb_drones: 4\n"
        "start_hub: start 0 0 [color=green]\n"
        "hub: junction 1 0 [color=yellow max_drones=2]\n"
        "hub: path_a 2 1 [color=blue]\n"
        "hub: path_a 2 -1 [color=blue]\n"
        "end_hub: goal 3 0 [color=red]\n"
        "connection: start-junction [max_link_capacity=2]\n"
        "connection: junction-path_a\n"
        "connection: junction-path_b\n"
        "connection: path_b-junction\n"
        "connection: path_a-goal\n"
        "connection: path_b-goal\n"
        )
    with pytest.raises(ParseError):
        parse_file(str(map_file))