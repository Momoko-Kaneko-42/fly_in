import tkinter as tk
from parse_map import MapData

TK_COLORS = {
    "red": "red",
    "green": "green",
    "crimson": "crimson",
    "brown": "brown",
    "gold": "gold",
    "maroon": "maroon",
    "orange": "orange",
    "purple": "purple",
    "black": "black",
    "darkred": "darkred",
    "violet": "violet",
}


def draw_map(map_data: MapData) -> None:
    # window
    root = tk.Tk() 
    root.title("fly_in Map")
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    window_width = int(screen_width * 0.9)
    window_height = int(screen_height * 0.9)
    
    root.geometry(f"{window_width}x{window_height}")

    # area for drawing
    canvas = tk.Canvas(
        root,
        width=window_width,
        height=window_height,
        bg="white"
    )

    # put Canvas into the window
    canvas.pack(padx=10, pady=10)

    # adjust the coordinates
    min_x = min(zone.x for zone in map_data.zones.values())
    max_x = max(zone.x for zone in map_data.zones.values())
    min_y = min(zone.y for zone in map_data.zones.values())
    max_y = max(zone.y for zone in map_data.zones.values())

    # Determine the map size
    map_width = max_x - min_x
    map_height = max_y - min_y

    # calculate scale
    canvas_width = window_width - 20
    canvas_height = window_height - 20
    margin = 50

    # 収まらない時はscaleが小さくなる。小さい方を採用することでマップ全体がCanvasに収まる。
    # max(map_width, 1)はx座標が全部同じ場合にゼロ除算を防ぐため。

    # 先に最大半径を仮にきめて、scaleを計算し、scaleが決まってから実際の半径を計算する。
    # 最小半径も決めておく(10）
    max_radius = 30
    scale_x =(
        canvas_width - margin * 2 - max_radius *2
    ) / max(map_width, 1)
    scale_y =(
        canvas_height - margin * 2 - max_radius *2
    ) / max(map_height, 1)
    
    scale = min(scale_x, scale_y)

    radius = max(10, min(30, 25 * scale / 100))

    # map_data.connectionsから接続を一つずつ取り出し、
    # 接続先のゾーン名を使って、map_data.zonesからそれぞれのゾーン情報を取得する。
    # 座標変換して二つのゾーンの中心を線で結ぶ
    for connection in map_data.connections:
        zone_a = map_data.zones[connection.zone_a]
        zone_b = map_data.zones[connection.zone_b]

        # canvas.create_line(
        #     (zone_a.x - min_x) * 100 + 75,
        #     (zone_a.y - min_y) * 100 + 75,
        #     (zone_b.x - min_x) * 100 + 75,
        #     (zone_b.y - min_y) * 100 + 75,
        #     fill="black",
        #     width=2
        # )

        canvas.create_line(
            (zone_a.x - min_x) * scale + 75,
            (zone_a.y - min_y) * scale + 75,
            (zone_b.x - min_x) * scale + 75,
            (zone_b.y - min_y) * scale + 75,
            fill="black",
            width=2
        )
    
    print("scale:", scale)
    print("map_width:", map_width)
    print("右端の中心座標:", map_width * scale + 75)
    print("右端の円の端:", map_width * scale + 75 + radius)

    # get all zones
    for zone in map_data.zones.values():
    # get start zone
    # zone = map_data.zones["start"]

    # drawing zone
    # マップ上のx座標を100倍する
    # +50 描画位置を少し右・下にずらす
    # +100 丸の大きさを50x50にしている（座標のまま渡すと左上に丸がくるため）

        center_x = (zone.x - min_x) * scale + 75
        center_y = (zone.y - min_y) * scale + 75
    
        tk_color = TK_COLORS.get(zone.color, "gray")
        canvas.create_oval(
            center_x - radius,
            center_y - radius,
            center_x + radius,
            center_y + radius,
            fill=tk_color
        )

        # drawing zone name
        font_size: int = max(6, min(14, int(9 * scale / 100)))
        print(f"scale: {scale}")
        print(f"font_size: {font_size}")
        print(type(font_size))
        canvas.create_text(
            center_x,
            center_y + 45 * scale / 100,
            text=zone.name,
            fill="black",
            font=("Arial", font_size)
        )

    print("canvas:", canvas_width, canvas_height)
    print("map:", map_width, map_height)
    print("scale:", scale)
    print("min:", min_x, min_y)
    print("max:", max_x, max_y)
    print("radius:", radius)
    # display the window and waiting for operation
    root.mainloop()