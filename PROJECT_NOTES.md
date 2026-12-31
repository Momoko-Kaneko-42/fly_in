## 現在の実装状況
```
.
├── Makefile
├── PROJECT_NOTES.md
├── README.md
├── display.py
├── draw_map.py
├── draw_map_1218.py
├── find_path.py
├── find_path_before.py
├── graph.py
├── main.py
├── parse_map.py
├── requirements.txt
├── run_drones.py
├── test.txt
├── tests
│   ├── test_assign_paths.py
│   ├── test_display.py
│   ├── test_draw_map.py
│   ├── test_find_path.py
│   ├── test_graph.py
│   ├── test_parse_map.py
│   └── test_run_drones.py
└── visualize.py

9 directories, 53 files
```


## テストの進捗
- マップの読み込み
- [x] parse_map.py：正常なマップの読み込み
- [x] parse_map.py：start が存在しない場合
- [x] parse_map.py：不正な接続先
- [x] parse_map.py：座標の不正な値(文字列)
- [x] parse_map.py：座標の不正な値(片方しかない)
- [x] parse_map.py：座標の不正な値(両方なし)
- [x] parse_map.py：座標の不正な値(小数)
- [x] parse_map.py：座標の不正な値(異なるゾーンに同じ座標)
- [x] parse_map.py：座標の不正な値(同じ接続の重複)
- [x] parse_map.py：座標の不正な値(座標の数が多い)
- [x] parse_map.py：重複したゾーン名

- グラフの構築
- [x] graph.py：正常な接続関係
- [x] graph.py：孤立したゾーン
- [x] graph.py：blockedを通らない

- これから追加するテスト
- 経路探索
- [x] find_paths.py：最短経路が見つかる
- [x] find_paths.py：同じ最短コストの経路が複数ある
- [x] find_paths.py：restricted zone のコストが反映される
- [x] find_paths.py： blockedを避ける
- [x] find_paths.py：ゴールに到達できない。到達できない時はNoneを返して終了するので、assert paths is Noneで確かめる
- [x] find_paths.py：循環する参照がある

- ドローンのシミュレーション
- [x] run_drones.py：1台のドローン
- [x] run_drones.py：複数台のドローン
- [ ] run_drones.py：zone_capability
- [ ] run_drones.py：link_capability
- [ ] run_drones.py：restricted zoneの移動時間（turn_outputsを見る）
- [ ] run_drones.py：複数台が同時に到着するケース
- [ ] run_drones.py：到着できないケース

- 出力関係
- [ ] assign_paths.py: 経路を複数のドローンに割り当てる
- [ ] assign_paths.py: ドローン数と経路数が異なるケース
- [ ] assign_paths.py: 色付き出力が正しい
- [ ] main.py: 想定したターン数を出力しているか
## README と　レビューに向けての進捗
- 設計上の判断とその理由
- [ ] READMEのダイクストラの説明
- [ ] アルゴリズムの効率
- [ ] 複雑さの計算（O(n),O(log n)などについて）
- [ ] 経路を再計算しているか、それともキャッシュしているか
- [ ] メモリ使用量への影響
- [ ] ビジュアル表示はシミュレーションの理解をどのように助けるかの説明

## 未解決の問題
- mypy --strict flake8
- run_drones()のテスト中に、restricted zoneへの移動で問題発生。本当は、接続路への移動を開始して欲しいのに、zone_countsが更新されていない（埋まっていることになっている）ために、移動を開始できないことがわかった。
到着の予約と、実際にゾーンを占有していることは分けて管理するように変更したいが、
まずは、移動できるかを確認する方法として、
1. 　移動先のゾーンに現在いるドローンをさがす。
for other_id, position in positions.items():
    current_zone = paths[other_id][position]

    if current_zone == next_zone:
        # このドローンは移動先のゾーンにいる
        ...

2.  そのドローンの次の移動先を見つける

        すでにpositionが最後の場合は範囲外アクセスになるので、
        if position < len(paths[other_id]) - 1:
            next_next_zone = paths[other_id][position + 1]

3. next_next_zoneに空きがあれば移動させられる
        capacity = map_data.zones[next_next_zone].max_drones
        link = tuple(sorted((next_zone, next_next_zone)))
        link_capacity = get_link_capacity(next_zone, next_next_zone, map_data)
