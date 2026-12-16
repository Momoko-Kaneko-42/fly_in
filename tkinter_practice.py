
import tkinter as tk

# ウィンドウを作る
root = tk.Tk()
root.title("Tkinter Practice")
root.geometry("500x400")

# 描画領域を作る
canvas = tk.Canvas(
    root,
    width=450,
    height=330,
    bg="white"
)

# ウィンドウに配置する
canvas.pack(padx=10, pady=10)

canvas.create_oval(
    50, 50, 100, 100,
    fill="red"
)

# 青い丸を描く
canvas.create_oval(
    150, 50, 200, 100,
    fill="blue"
)

canvas.create_line(
    100, 75, 150, 75,
    fill="black",
    width=2
)

canvas.create_text(
    75, 75,
    text="A",
    fill="white",
    font=("Arial", 16, "bold")
)

# ウィンドウを表示する
root.mainloop()