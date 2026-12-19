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

# 移動する座標の計算をする。
def interpolate(
        start: tuple[float, float], 
        end: tuple[float, float],
        t: float) -> tuple[float, float]:
    x = start[0] + (end[0] - start[0]) * t
    y = start[1] + (end[1] - start[1]) * t

    return x, y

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

    max_radius = 30
    scale_x =(
        canvas_width - margin * 2 - max_radius *2
    ) / max(map_width, 1)
    scale_y =(
        canvas_height - margin * 2 - max_radius *2
    ) / max(map_height, 1)
    
    scale = min(scale_x, scale_y)

    radius = max(10, min(30, 25 * scale / 100))

    for connection in map_data.connections:
        zone_a = map_data.zones[connection.zone_a]
        zone_b = map_data.zones[connection.zone_b]

        canvas.create_line(
            (zone_a.x - min_x) * scale + 75,
            (zone_a.y - min_y) * scale + 75,
            (zone_b.x - min_x) * scale + 75,
            (zone_b.y - min_y) * scale + 75,
            fill="black",
            width=2
        )
    
    # get all zones
    for zone in map_data.zones.values():
        # drawing zone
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
        canvas.create_text(
            center_x,
            center_y + 45 * scale / 100,
            text=zone.name,
            fill="black",
            font=("Arial", font_size)
        )

    # Draw one drone at the start zone
    # スタートゾーンの名前（map_data.startから）をキーにしてZoneオブジェクトを取得し
    # 座標を得る
    start_zone: Zone = map_data.zones[map_data.start]

    drone_x = (start_zone.x - min_x) * scale + 75
    drone_y = (start_zone.y - min_y) * scale + 75

    drone_radius = 8

    drone_id = canvas.create_oval(
        drone_x - drone_radius,
        drone_y - drone_radius,
        drone_x + drone_radius,
        drone_y + drone_radius,
        fill="blue",
        outline="black"
    )

    drone_number_id = canvas.create_text(
        drone_x,
        drone_y,
        text="1",
        fill="white",
        font=("Arial", 9, "bold")
    )

    path = [
        map_data.start,
        "gate_hell1",
        "gate_hell2",
        map_data.end
    ]


    def move_drone(path, position, step):
#         1. 現在の区間の始点と終点の座標を取得する。
        current_zone = map_data.zones[path[position]]
        current_x = (current_zone.x - min_x) * scale + 75
        current_y = (current_zone.y - min.x) * scale + 75

        # Get the next zone
        next_zone = map_data.zones[path[position + 1]]

        next_x = (next_zone.x - min_x) * scale + 75
        next_y = (next_zone.y - min_y) * scale + 75
        
        # 2. t = step / steps で進み具合を計算する。
        t = step / steps

        # 3. interpolate() で今回表示する座標を計算する。
        if t == 1:
            position += 1
            step = 0
        elif step < steps:
        # 4. canvas.coords() でドローンと番号を移動する。
        # 5. step += 1 して、次の描画を after() で予約する。
        
        


        # Move the drone
        canvas.coords(
            drone_id,
            next_x - drone_radius,
            next_y - drone_radius,
            next_x + drone_radius,
            next_y + drone_radius
        )

        # Move the drone number
        canvas.coords(
            drone_number_id,
            next_x,
            next_y
        )
        # Schedule the next movement
        if position + 1 < len(path) - 1:
            canvas.after(1000, move_drone, path, position + 1)

    canvas.after(1000, move_drone, path, 0)    
    # display the window and waiting for operation
    root.mainloop()
