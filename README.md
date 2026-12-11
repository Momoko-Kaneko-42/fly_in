*This project has been created as part of the 42 curriculum by mkaneko.*

# Fly-in

## index
    Description
    Instruction
    Resource
    
## Description
複数のドローンを接続されたゾーン間で移動させつつ、シミュレーションターンを最小限に抑え、移動制約を管理する、効率的なドローンルーティングシステムを設計する。
どの経路をどのドローンに使わせると全員が最も早く到着するかという最適化問題を解決し、シミュレーションの視覚的なフィードバックを提供する。

## Instruction
１．　与えられたmap.txtを１行ずつ読み、コメントや空行を飛ばし、種別ごとの生のdicrへ変換する。エラー時は行番号付きで例外を出す。
２．　１．のデータの意味のチェックを行う。
    ・ゾーン名の重複
    ・start/endが一つずつか
    ・connectionの両端が存在するか
    ・同じ接続の重複
    ・max_drones/ max_link_capability/ nb_dronesが正の値か
３．　グラフ構造用にデータを整形する。
４．　まずは１台だけ動くようにする。
    1台だけ動かす第一歩のイメージ

    (1)隣接リストを作る(map_data.connections は双方向なので、両側に追加)
        データの形の例
        graph = {
            "hub": ["roof1", "corridorA"],
            "roof1": ["hub", "roof2"],
            "roof2": ["roof1", "tunnelB"],
            "corridorA: ["hob", "tunnelB"],
            "tunnelB": ["corridorA", "goal"],
        }
    (2)移動コストを返す関数を作る
    (3)ターン数が最小になる経路を求める(重み付きの最短経路なので、ダイクストラ法)
    (4)経路を、ターンごとの動きに展開する

2と3はこんな形になります。
'''
import heapq

(2)移動コストの計算
’’’
def move_cost(zone: Zone) -> int:
    return 2 if zone.zone_type == "restricted" else 1
’’’

(3)最短経路
’’’
def shortest_path(map_data: MapData,
                  neighbors: dict[str, list[str]]) -> list[str] | None:
    start, end = map_data.start, map_data.end
    dist = {start: 0}
    prev: dict[str, str] = {}
    heap = [(0, start)]  # (ここまでのターン数, ゾーン名)
    while heap:
        d, current = heapq.heappop(heap)
        if d > dist[current]:
            continue  # 古い情報なので無視
        if current == end:
            break
        for nxt in neighbors[current]:
            zone = map_data.zones[nxt]
            if zone.zone_type == "blocked":
                continue
            nd = d + move_cost(zone)
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                prev[nxt] = current
                heapq.heappush(heap, (nd, nxt))
    if end not in dist:
        return None  # 到達不能
    path = [end]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()
    return path
'''

    隣接リストを作った後、まず1台だけ経路を探す関数を作成した。
    - 幅優先探索(BFS Breadth_First Search) の考え方で作成。
    (1)どこから来たかを記録。
    (2)新しいゾーンを見つけるたびに記録する。新しいゾーンかどうかはどこから来たかの記録に存在するかで確認できる。
    (3)goalについたら、どこから来たかの記録をgoalからstartへとたどりつつリストにし、最後に逆順にする。
    注意点・find_path が返す最短経路は、「何ターンで着くか」で最短とは限らない。
    今のBFSは、ゾーンの数が少ない経路を探します。
    制限ゾーンを通る近道より、普通のゾーンだけを通る遠回りのほうが速い場合がある。

    移動コストの前に、経路を出力する関数（経路のリストを要件の形式に整えて出力）を作成。

    ここまで作った後、単純に最短経路を求めることと、この課題の、複数のドローンが全体で最小ターンでゴールすることとは違うこと、各ゾーンに収容できる台数や接続路にいてもいいだ台数の条件をどのように管理するか考えた。    

### Data Architecture
| 変数 |	管理するもの |
| --- | --- |
| paths |	ドローンごとの経路 |
| positions | 経路上の現在位置 |
| moving |	移動完了までの残りターン |
| zone_counts	| ゾーンごとの使用台数 |
| link_counts	| 接続路ごとの使用台数 |

どの処理が、どのデータを変更するのかを明確にする必要があった。

例として、ドローン１がAからBへ移動する場合、
実際の移動処理の中で、データの確認と更新をする手順は以下の通りである。
(1)pathsとpositionsから、次の移動先Bを調べる。
(2)movingですでに移動中ではないかを確認する。
(3)zone_countsでBに空きがないか確認。
(4)link_countsでA-B間で空きがあるか確認。
(5)移動可能ならBを予約
(6)A-B間の使用数を増やす。
(7)Aの収容数を減らす。
(8)movingを更新
(9)移動完了後、A-B間の使用数を減らし、positionsを進める。

(1)~(8)をstart_move()
(9)をfinish_move()
として、処理を分けることにし、複数ドローンのシミュレーションでも、一台ずつ同じ処理を呼び出せるようにしようと考えた。
### Algorithm
ダイクストラ法；スタートから近い順に最短コストを確定させていく。重み（距離・時間・運賃など）が全て０以上のグラフで使われる。

A*：ダイクストラ法のコストに、「ゴールまでの推定距離（ヒューリスティック）を足して、ゴールに近い方向を優先的に探す。位置情報がある経路探索でよく使われる。
幅優先探索：スタートから１歩ずつ同心円状に広げるように探索する。重みが均一がグラフや迷路でステップ数が最小の経路をさがす。

＜条件付き・動的変化に対応する手法＞
ベルマン・フォード法：負の重み（コストが減る・マイナスになる条件）があるグラフでも最短経路を求められる。ダイクストラ法より計算量が大きめだが、条件が複雑な場面で使われる。

D*：探索中や移動中に「障害物が出現した」「通行止めになった」といった環境変化が起きても、最初からやり直さずに経路を再計算しやすい。

＜広域マップ・高速化向け＞
階層化・ラベリング系手法（ハブラベリング）事前計算や階層構造を使って超高速に最短経路を出す。

## Resources
A＊アルゴリズムについて
https://learngraphtheory.org/ja/algorithm/a-star

高速な経路探索アルゴリズムの実装と課題
https://qiita.com/navitime_tech/items/bfc29b3290cadb8125a9
### Usage of AI

