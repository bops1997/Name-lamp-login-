import tkinter as tk
from tkinter import messagebox
import math

# -----------------------------
# Modern Lamp Pull Login UI
# -----------------------------

BG = "#0f172a"          # dark navy
CARD = "#111827"        # card background
ACCENT = "#f59e0b"      # warm lamp light
TEXT = "#f8fafc"
SUBTEXT = "#94a3b8"
INPUT_BG = "#1e293b"
INPUT_FG = "#e2e8f0"
SUCCESS = "#22c55e"
ERROR = "#ef4444"
CORD = "#d1d5db"

VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"


class LampLoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lamp Pull Login")
        self.root.geometry("900x560")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.dragging = False
        self.light_on = False
        self.cord_original_y2 = 190
        self.max_pull_y = 300
        self.login_triggered = False

        self.build_ui()

    def build_ui(self):
        # Main layout
        self.left_frame = tk.Frame(self.root, bg=BG, width=420, height=560)
        self.left_frame.pack(side="left", fill="both")
        self.left_frame.pack_propagate(False)

        self.right_frame = tk.Frame(self.root, bg=BG, width=480, height=560)
        self.right_frame.pack(side="right", fill="both")
        self.right_frame.pack_propagate(False)

        # Lamp canvas
        self.canvas = tk.Canvas(
            self.left_frame,
            bg=BG,
            width=420,
            height=560,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.draw_lamp_scene()

        # Login card
        self.card = tk.Frame(self.right_frame, bg=CARD, bd=0)
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=360, height=400)

        self.title_label = tk.Label(
            self.card,
            text="Welcome Back",
            fg=TEXT,
            bg=CARD,
            font=("Helvetica", 24, "bold")
        )
        self.title_label.pack(pady=(35, 8))

        self.subtitle_label = tk.Label(
            self.card,
            text="Enter your credentials and pull the lamp cord",
            fg=SUBTEXT,
            bg=CARD,
            font=("Helvetica", 11)
        )
        self.subtitle_label.pack(pady=(0, 25))

        self.username_label = tk.Label(
            self.card,
            text="Username",
            fg=TEXT,
            bg=CARD,
            anchor="w",
            font=("Helvetica", 10, "bold")
        )
        self.username_label.pack(fill="x", padx=35)

        self.username_entry = tk.Entry(
            self.card,
            bg=INPUT_BG,
            fg=INPUT_FG,
            insertbackground=TEXT,
            relief="flat",
            font=("Helvetica", 12)
        )
        self.username_entry.pack(fill="x", padx=35, pady=(8, 18), ipady=12)

        self.password_label = tk.Label(
            self.card,
            text="Password",
            fg=TEXT,
            bg=CARD,
            anchor="w",
            font=("Helvetica", 10, "bold")
        )
        self.password_label.pack(fill="x", padx=35)

        self.password_entry = tk.Entry(
            self.card,
            bg=INPUT_BG,
            fg=INPUT_FG,
            insertbackground=TEXT,
            relief="flat",
            show="*",
            font=("Helvetica", 12)
        )
        self.password_entry.pack(fill="x", padx=35, pady=(8, 18), ipady=12)

        self.info_label = tk.Label(
            self.card,
            text="Tip: Pull the lamp string to login",
            fg=ACCENT,
            bg=CARD,
            font=("Helvetica", 10, "italic")
        )
        self.info_label.pack(pady=(8, 16))

        self.status_label = tk.Label(
            self.card,
            text="",
            fg=TEXT,
            bg=CARD,
            font=("Helvetica", 10, "bold")
        )
        self.status_label.pack()

        # Bind enter key also to login
        self.root.bind("<Return>", lambda event: self.attempt_login())

    def draw_lamp_scene(self):
        # Background glow
        self.glow = self.canvas.create_oval(
            40, 80, 380, 430,
            fill="",
            outline=""
        )

        # Ceiling wire
        self.canvas.create_line(210, 0, 210, 60, fill="#475569", width=3)

        # Lamp shade
        self.lamp_top = self.canvas.create_polygon(
            160, 60, 260, 60, 235, 120, 185, 120,
            fill="#334155",
            outline=""
        )

        # Bulb
        self.bulb = self.canvas.create_oval(
            192, 112, 228, 148,
            fill="#475569",
            outline=""
        )

        # Light beam
        self.light_beam = self.canvas.create_polygon(
            180, 125, 240, 125, 310, 390, 110, 390,
            fill="",
            outline=""
        )

        # Cord
        self.cord_line = self.canvas.create_line(
            280, 60, 280, self.cord_original_y2,
            fill=CORD,
            width=2
        )

        # Pull knob
        self.cord_knob = self.canvas.create_oval(
            270, self.cord_original_y2 - 10, 290, self.cord_original_y2 + 10,
            fill=ACCENT,
            outline=""
        )

        # Decorative text
        self.canvas.create_text(
            210, 455,
            text="Pull the lamp cord to login",
            fill=SUBTEXT,
            font=("Helvetica", 14, "bold")
        )
        self.canvas.create_text(
            210, 485,
            text="A playful, modern interaction",
            fill="#64748b",
            font=("Helvetica", 10)
        )

        # Bind drag events
        self.canvas.tag_bind(self.cord_knob, "<ButtonPress-1>", self.start_drag)
        self.canvas.tag_bind(self.cord_knob, "<B1-Motion>", self.drag_cord)
        self.canvas.tag_bind(self.cord_knob, "<ButtonRelease-1>", self.release_cord)

    def start_drag(self, event):
        self.dragging = True

    def drag_cord(self, event):
        if not self.dragging or self.login_triggered:
            return

        y = max(self.cord_original_y2, min(event.y, self.max_pull_y))
        self.canvas.coords(self.cord_line, 280, 60, 280, y)
        self.canvas.coords(self.cord_knob, 270, y - 10, 290, y + 10)

        # Turn light on while pulling
        if y > self.cord_original_y2 + 30:
            self.turn_light_on()

    def release_cord(self, event):
        if not self.dragging or self.login_triggered:
            return

        self.dragging = False
        knob_coords = self.canvas.coords(self.cord_knob)
        current_y = (knob_coords[1] + knob_coords[3]) / 2

        if current_y >= self.cord_original_y2 + 70:
            self.login_triggered = True
            self.attempt_login()
        else:
            self.animate_cord_back()

    def animate_cord_back(self):
        knob_coords = self.canvas.coords(self.cord_knob)
        current_y = (knob_coords[1] + knob_coords[3]) / 2

        if current_y <= self.cord_original_y2:
            self.canvas.coords(self.cord_line, 280, 60, 280, self.cord_original_y2)
            self.canvas.coords(
                self.cord_knob,
                270, self.cord_original_y2 - 10,
                290, self.cord_original_y2 + 10
            )
            self.turn_light_off()
            return

        new_y = current_y - 8
        self.canvas.coords(self.cord_line, 280, 60, 280, new_y)
        self.canvas.coords(self.cord_knob, 270, new_y - 10, 290, new_y + 10)
        self.root.after(10, self.animate_cord_back)

    def turn_light_on(self):
        if self.light_on:
            return

        self.light_on = True
        self.canvas.itemconfig(self.bulb, fill=ACCENT)
        self.canvas.itemconfig(self.light_beam, fill="#f59e0b", stipple="gray25")
        self.canvas.itemconfig(self.glow, fill="#fbbf24", stipple="gray25")
        self.animate_glow()

    def turn_light_off(self):
        self.light_on = False
        self.canvas.itemconfig(self.bulb, fill="#475569")
        self.canvas.itemconfig(self.light_beam, fill="")
        self.canvas.itemconfig(self.glow, fill="")

    def animate_glow(self):
        if not self.light_on:
            return

        # simple pulse effect
        t = math.sin(self.root.winfo_pointerx() * 0.01)  # tiny motion effect
        pad = 10 + abs(t) * 10
        self.canvas.coords(self.glow, 40 - pad, 80 - pad, 380 + pad, 430 + pad)
        self.root.after(120, self.animate_glow)

    def attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        self.status_label.config(text="Authenticating...", fg=ACCENT)
        self.root.after(700, lambda: self.finish_login(username, password))

    def finish_login(self, username, password):
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            self.status_label.config(text="Access Granted ✓", fg=SUCCESS)
            self.show_success_screen()
        else:
            self.status_label.config(text="Invalid username or password", fg=ERROR)
            self.login_triggered = False
            self.animate_cord_back()

    def show_success_screen(self):
        for widget in self.card.winfo_children():
            widget.destroy()

        tk.Label(
            self.card,
            text="✨ Logged In",
            fg=TEXT,
            bg=CARD,
            font=("Helvetica", 26, "bold")
        ).pack(pady=(100, 12))

        tk.Label(
            self.card,
            text="The lamp let you in.",
            fg=ACCENT,
            bg=CARD,
            font=("Helvetica", 14, "italic")
        ).pack(pady=8)

        tk.Label(
            self.card,
            text="This is where your dashboard or next screen can open.",
            fg=SUBTEXT,
            bg=CARD,
            font=("Helvetica", 11)
        ).pack(pady=8)

        tk.Button(
            self.card,
            text="Exit",
            command=self.root.destroy,
            bg=ACCENT,
            fg="black",
            relief="flat",
            font=("Helvetica", 11, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        ).pack(pady=30)


if __name__ == "__main__":
    root = tk.Tk()
    app = LampLoginApp(root)
    root.mainloop()
