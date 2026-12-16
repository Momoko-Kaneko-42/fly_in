import tkinter as tk
from parse_map import MapData

def draw_map(map_data: MapData) -> None:
    # window
    root = tk.Tk() 
    root.title("fly_in Map")
    root.geometry("600x500")

    # area for drawing
    canvas = tk.Canvas(
        root,
        width=580,
        height=450,
        bg="white"
    )

    # put Canvas into the window
    canvas.pack(padx=10, pady=10)

    # adjust the coordinates
    min_x = min(zone.x for zone in map_data.zones.values())
    min_y = min(zone.y for zone in map_data.zones.values())

    # map_data.connectionsから接続を一つずつ取り出し、
    # 接続先のゾーン名を使って、map_data.zonesからそれぞれのゾーン情報を取得する。
    # 座標変換して二つのゾーンの中心を線で結ぶ
    for connection in map_data.connections:
        zone_a = map_data.zones[connection.zone_a]
        zone_b = map_data.zones[connection.zone_b]

        canvas.create_line(
            (zone_a.x - min_x) * 100 + 75,
            (zone_a.y - min_y) * 100 + 75,
            (zone_b.x - min_x) * 100 + 75,
            (zone_b.y - min_y) * 100 + 75,
            fill="black",
            width=2
        )

    # get all zones
    for zone in map_data.zones.values():
    # get start zone
    # zone = map_data.zones["start"]

    # drawing zone
    # マップ上のx座標を100倍する
    # +50 描画位置を少し右・下にずらす
    # +100 丸の大きさを50x50にしている（座標のまま渡すと左上に丸がくるため）

        canvas.create_oval(
            (zone.x - min_x) * 100 + 50,
            (zone.y - min_y) * 100 + 50,
            (zone.x - min_x) * 100 + 100,
            (zone.y - min_y) * 100 + 100,
            fill=zone.color
        )

        # drawing zone name
        canvas.create_text(
            (zone.x - min_x) * 100 + 75,
            (zone.y - min_y) * 100 + 115,
            text=zone.name,
            fill="black",
            font=("Arial", 9)
        )

    # display the window and waiting for operation
    root.mainloop()