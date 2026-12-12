import tkinter as tk
from tkinter import filedialog, colorchooser

class Paint:
    def __init__(self, root):
        self.root = root
        self.root.title("Paint")
        self.root.configure(bg="#2b2b2b")

        self.color = "black"
        self.brush_size = 5
        self.eraser_mode = False

        # --- Панель инструментов ---
        panel = tk.Frame(root, bg="#2b2b2b", pady=5)
        panel.pack(fill="x")

        tk.Button(panel, text="🎨 Цвет", command=self.pick_color,
                  bg="#3c3f41", fg="white", relief="flat").pack(side="left", padx=4)
        tk.Button(panel, text="🧽 Ластик", command=self.toggle_eraser,
                  bg="#3c3f41", fg="white", relief="flat").pack(side="left", padx=4)
        tk.Button(panel, text="🗑 Очистить", command=self.clear_canvas,
                  bg="#3c3f41", fg="white", relief="flat").pack(side="left", padx=4)
        tk.Button(panel, text="💾 Сохранить", command=self.save,
                  bg="#3c3f41", fg="white", relief="flat").pack(side="left", padx=4)

        # Толщина кисти
        self.size_label = tk.Label(panel, text=f"Кисть: {self.brush_size}",
                                   bg="#2b2b2b", fg="white")
        self.size_label.pack(side="left", padx=10)
        tk.Scale(panel, from_=1, to=50, orient="horizontal",
                 command=self.change_size, length=150, bg="#2b2b2b",
                 fg="white", troughcolor="#555", highlightthickness=0
                 ).pack(side="left")

        # --- Холст ---
        self.canvas = tk.Canvas(root, bg="white", cursor="pencil")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<Button-1>", self.draw)  # точка по клику
        self.old_x, self.old_y = None, None

        # Подсказка
        tk.Label(root, text="Рисуйте, удерживая левую кнопку мыши",
                 bg="#2b2b2b", fg="#888").pack(fill="x")

    def draw(self, event):
        color = "white" if self.eraser_mode else self.color
        if self.old_x and self.old_y:
            self.canvas.create_line(self.old_x, self.old_y, event.x, event.y,
                                    width=self.brush_size, fill=color,
                                    capstyle=tk.ROUND, smooth=True)
        else:
            # ставим точку
            r = self.brush_size / 2
            self.canvas.create_oval(event.x - r, event.y - r,
                                    event.x + r, event.y + r,
                                    fill=color, outline=color)
        self.old_x, self.old_y = event.x, event.y

    def pick_color(self):
        color = colorchooser.askcolor(color=self.color)[1]
        if color:
            self.color = color
            self.eraser_mode = False

    def toggle_eraser(self):
        self.eraser_mode = not self.eraser_mode

    def change_size(self, value):
        self.brush_size = int(value)
        self.size_label.config(text=f"Кисть: {self.brush_size}")

    def clear_canvas(self):
        self.canvas.delete("all")

    def save(self):
        # Сохраняем как PostScript — tkinter умеет это из коробки
        file = filedialog.asksaveasfilename(
            defaultextension=".ps",
            filetypes=[("PostScript", "*.ps"), ("Все файлы", "*.*")])
        if file:
            self.canvas.postscript(file=file)
            print(f"Сохранено: {file}")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("900x600")
    Paint(root)
    root.mainloop()
