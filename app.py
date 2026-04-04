import tkinter as tk
import random

# -----------------------------
# THEME
# -----------------------------
BG = "#0f172a"
PANEL = "#111827"
PANEL_2 = "#1e293b"
TEXT = "#f8fafc"
SUBTEXT = "#94a3b8"
ACCENT = "#f59e0b"
SUCCESS = "#22c55e"
ERROR = "#ef4444"
CORD = "#d1d5db"

VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"


class LampLoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lamp Pull Login")
        self.root.geometry("1180x700")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.dragging = False
        self.cord_original_y2 = 200
        self.max_pull_y = 320
        self.login_triggered = False

        self.particles = []
        self.current_page = "Dashboard"

        self.build_login_ui()

    # -----------------------------
    # LOGIN UI
    # -----------------------------
    def build_login_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.left_frame = tk.Frame(self.root, bg=BG, width=460, height=700)
        self.left_frame.pack(side="left", fill="both")
        self.left_frame.pack_propagate(False)

        self.right_frame = tk.Frame(self.root, bg=BG, width=720, height=700)
        self.right_frame.pack(side="right", fill="both")
        self.right_frame.pack_propagate(False)

        self.canvas = tk.Canvas(
            self.left_frame,
            bg=BG,
            width=460,
            height=700,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.draw_lamp_scene()

        self.card = tk.Frame(self.right_frame, bg=PANEL)
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=460)

        tk.Label(
            self.card,
            text="Welcome Back",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 26, "bold")
        ).pack(pady=(45, 8))

        tk.Label(
            self.card,
            text="Sign in by pulling the lamp cord",
            fg=SUBTEXT,
            bg=PANEL,
            font=("Helvetica", 11)
        ).pack(pady=(0, 30))

        tk.Label(
            self.card,
            text="Username",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 10, "bold"),
            anchor="w"
        ).pack(fill="x", padx=40)

        self.username_entry = tk.Entry(
            self.card,
            bg=PANEL_2,
            fg=TEXT,
            relief="flat",
            insertbackground=TEXT,
            font=("Helvetica", 12)
        )
        self.username_entry.pack(fill="x", padx=40, pady=(8, 20), ipady=12)

        tk.Label(
            self.card,
            text="Password",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 10, "bold"),
            anchor="w"
        ).pack(fill="x", padx=40)

        self.password_entry = tk.Entry(
            self.card,
            bg=PANEL_2,
            fg=TEXT,
            relief="flat",
            insertbackground=TEXT,
            show="*",
            font=("Helvetica", 12)
        )
        self.password_entry.pack(fill="x", padx=40, pady=(8, 20), ipady=12)

        tk.Label(
            self.card,
            text="Demo login: admin / 1234",
            fg=ACCENT,
            bg=PANEL,
            font=("Helvetica", 10, "italic")
        ).pack(pady=(5, 14))

        self.status_label = tk.Label(
            self.card,
            text="",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 10, "bold")
        )
        self.status_label.pack()

        self.root.bind("<Return>", lambda event: self.attempt_login())

    def draw_lamp_scene(self):
        # soft glow area
        self.glow = self.canvas.create_oval(55, 90, 395, 420, fill="", outline="")

        # top wire
        self.canvas.create_line(230, 0, 230, 60, fill="#475569", width=3)

        # lamp shade
        self.canvas.create_polygon(
            175, 60, 285, 60, 255, 130, 205, 130,
            fill="#334155",
            outline=""
        )

        # bulb
        self.bulb = self.canvas.create_oval(
            212, 120, 248, 156,
            fill="#475569",
            outline=""
        )

        # light beam
        self.light_beam = self.canvas.create_polygon(
            200, 135, 260, 135, 330, 420, 130, 420,
            fill="",
            outline=""
        )

        # cord
        self.cord_line = self.canvas.create_line(
            320, 60, 320, self.cord_original_y2,
            fill=CORD,
            width=2
        )

        self.knob = self.canvas.create_oval(
            309, self.cord_original_y2 - 11,
            331, self.cord_original_y2 + 11,
            fill=ACCENT,
            outline=""
        )

        self.canvas.create_text(
            230, 510,
            text="Pull the lamp cord\nto unlock your workspace",
            fill=SUBTEXT,
            font=("Helvetica", 18, "bold"),
            justify="center"
        )

        self.canvas.tag_bind(self.knob, "<ButtonPress-1>", self.start_drag)
        self.canvas.tag_bind(self.knob, "<B1-Motion>", self.drag)
        self.canvas.tag_bind(self.knob, "<ButtonRelease-1>", self.release)

    def start_drag(self, event):
        self.dragging = True

    def drag(self, event):
        if not self.dragging or self.login_triggered:
            return

        y = max(self.cord_original_y2, min(event.y, self.max_pull_y))
        self.canvas.coords(self.cord_line, 320, 60, 320, y)
        self.canvas.coords(self.knob, 309, y - 11, 331, y + 11)

        if y > self.cord_original_y2 + 20:
            self.turn_light_on()

    def release(self, event):
        if not self.dragging or self.login_triggered:
            return

        self.dragging = False
        coords = self.canvas.coords(self.knob)
        y = (coords[1] + coords[3]) / 2

        if y > self.cord_original_y2 + 70:
            self.login_triggered = True
            self.attempt_login()
        else:
            self.animate_cord_back()

    def animate_cord_back(self):
        coords = self.canvas.coords(self.knob)
        current_y = (coords[1] + coords[3]) / 2

        if current_y <= self.cord_original_y2:
            self.canvas.coords(self.cord_line, 320, 60, 320, self.cord_original_y2)
            self.canvas.coords(self.knob, 309, self.cord_original_y2 - 11, 331, self.cord_original_y2 + 11)
            self.turn_light_off()
            return

        new_y = current_y - 8
        self.canvas.coords(self.cord_line, 320, 60, 320, new_y)
        self.canvas.coords(self.knob, 309, new_y - 11, 331, new_y + 11)
        self.root.after(10, self.animate_cord_back)

    def turn_light_on(self):
        self.canvas.itemconfig(self.bulb, fill=ACCENT)
        self.canvas.itemconfig(self.light_beam, fill="#f59e0b", stipple="gray25")
        self.canvas.itemconfig(self.glow, fill="#fde68a", stipple="gray25")

    def turn_light_off(self):
        self.canvas.itemconfig(self.bulb, fill="#475569")
        self.canvas.itemconfig(self.light_beam, fill="")
        self.canvas.itemconfig(self.glow, fill="")

    def attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        self.status_label.config(text="Authenticating...", fg=ACCENT)
        self.root.after(700, lambda: self.finish_login(username, password))

    def finish_login(self, username, password):
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            self.build_dashboard_ui()
        else:
            self.status_label.config(text="Invalid username or password", fg=ERROR)
            self.login_triggered = False
            self.animate_cord_back()

    # -----------------------------
    # DASHBOARD UI
    # -----------------------------
    def build_dashboard_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        # Sidebar
        self.sidebar = tk.Frame(self.root, bg="#0b1220", width=240, height=700)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Main area
        self.main = tk.Frame(self.root, bg=BG, width=940, height=700)
        self.main.pack(side="right", fill="both", expand=True)
        self.main.pack_propagate(False)

        self.build_sidebar()
        self.build_topbar()
        self.build_dashboard_content()
        self.animate_dashboard_particles()

    def build_sidebar(self):
        tk.Label(
            self.sidebar,
            text="Lumièra",
            fg=TEXT,
            bg="#0b1220",
            font=("Helvetica", 24, "bold")
        ).pack(anchor="w", padx=24, pady=(28, 6))

        tk.Label(
            self.sidebar,
            text="Creative control panel",
            fg=SUBTEXT,
            bg="#0b1220",
            font=("Helvetica", 10)
        ).pack(anchor="w", padx=24, pady=(0, 26))

        self.nav_buttons = {}
        nav_items = ["Dashboard", "Analytics", "Projects", "Messages", "Settings"]

        for item in nav_items:
            btn = tk.Button(
                self.sidebar,
                text=f"   {item}",
                anchor="w",
                bg="#0b1220",
                fg=TEXT if item == self.current_page else SUBTEXT,
                activebackground=PANEL_2,
                activeforeground=TEXT,
                relief="flat",
                bd=0,
                font=("Helvetica", 12, "bold"),
                padx=18,
                pady=12,
                command=lambda name=item: self.switch_page(name),
                cursor="hand2"
            )
            btn.pack(fill="x", padx=14, pady=4)
            self.nav_buttons[item] = btn

        tk.Frame(self.sidebar, bg="#1f2937", height=1).pack(fill="x", padx=20, pady=22)

        quick_box = tk.Frame(self.sidebar, bg=PANEL, width=190, height=140)
        quick_box.pack(padx=18, pady=6, fill="x")
        quick_box.pack_propagate(False)

        tk.Label(
            quick_box,
            text="Magic Lamp Mode",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 12, "bold")
        ).pack(anchor="w", padx=14, pady=(14, 6))

        tk.Label(
            quick_box,
            text="Your workspace is glowing.\nBuild something wild today.",
            fg=SUBTEXT,
            bg=PANEL,
            justify="left",
            font=("Helvetica", 10)
        ).pack(anchor="w", padx=14)

        tk.Button(
            quick_box,
            text="Light It Up",
            bg=ACCENT,
            fg="black",
            relief="flat",
            font=("Helvetica", 10, "bold"),
            cursor="hand2",
            command=self.flash_message
        ).pack(anchor="w", padx=14, pady=12)

    def build_topbar(self):
        self.topbar = tk.Frame(self.main, bg=BG, height=90)
        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)

        left = tk.Frame(self.topbar, bg=BG)
        left.pack(side="left", padx=28, pady=20)

        self.page_title = tk.Label(
            left,
            text=self.current_page,
            fg=TEXT,
            bg=BG,
            font=("Helvetica", 26, "bold")
        )
        self.page_title.pack(anchor="w")

        self.page_subtitle = tk.Label(
            left,
            text="A bold and colorful dashboard experience",
            fg=SUBTEXT,
            bg=BG,
            font=("Helvetica", 11)
        )
        self.page_subtitle.pack(anchor="w", pady=(4, 0))

        right = tk.Frame(self.topbar, bg=BG)
        right.pack(side="right", padx=28)

        tk.Label(
            right,
            text="Pushya ✨",
            fg=TEXT,
            bg=BG,
            font=("Helvetica", 12, "bold")
        ).pack(anchor="e", pady=(22, 2))

        tk.Label(
            right,
            text="Creative User",
            fg=SUBTEXT,
            bg=BG,
            font=("Helvetica", 10)
        ).pack(anchor="e")

    def clear_main_content(self):
        if hasattr(self, "content_frame"):
            self.content_frame.destroy()

    def build_dashboard_content(self):
        self.clear_main_content()

        self.content_frame = tk.Frame(self.main, bg=BG)
        self.content_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        # Hero section
        hero = tk.Canvas(
            self.content_frame,
            bg="#0b1020",
            height=170,
            highlightthickness=0
        )
        hero.pack(fill="x", pady=(0, 18))
        self.hero_canvas = hero

        hero.create_rectangle(0, 0, 920, 170, fill="#0b1020", outline="")
        hero.create_oval(620, -40, 860, 160, fill="#7c3aed", outline="")
        hero.create_oval(700, 20, 930, 200, fill="#06b6d4", outline="")
        hero.create_oval(520, 40, 740, 220, fill="#f59e0b", outline="")

        hero.create_text(
            32, 42,
            anchor="w",
            text="Welcome to your colorful workspace",
            fill=TEXT,
            font=("Helvetica", 22, "bold")
        )
        hero.create_text(
            32, 82,
            anchor="w",
            text="Your lamp login now opens into a mini product dashboard.",
            fill="#d1d5db",
            font=("Helvetica", 11)
        )
        hero.create_text(
            32, 122,
            anchor="w",
            text="⚡ Live vibe   •   🌈 Motion   •   🚀 Product feel",
            fill=ACCENT,
            font=("Helvetica", 12, "bold")
        )

        # Stats cards
        stats_row = tk.Frame(self.content_frame, bg=BG)
        stats_row.pack(fill="x", pady=(0, 18))

        self.create_stat_card(stats_row, "Active Projects", "12", "#3b82f6").pack(side="left", fill="both", expand=True, padx=(0, 10))
        self.create_stat_card(stats_row, "Ideas Captured", "38", "#ec4899").pack(side="left", fill="both", expand=True, padx=10)
        self.create_stat_card(stats_row, "Tasks Done", "94", "#22c55e").pack(side="left", fill="both", expand=True, padx=10)
        self.create_stat_card(stats_row, "Energy Level", "99%", "#f59e0b").pack(side="left", fill="both", expand=True, padx=(10, 0))

        # Lower grid
        lower = tk.Frame(self.content_frame, bg=BG)
        lower.pack(fill="both", expand=True)

        left_panel = tk.Frame(lower, bg=PANEL, width=560, height=320)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        left_panel.pack_propagate(False)

        right_panel = tk.Frame(lower, bg=PANEL, width=320, height=320)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
        right_panel.pack_propagate(False)

        self.build_activity_panel(left_panel)
        self.build_quick_actions(right_panel)

    def build_activity_panel(self, parent):
        tk.Label(
            parent,
            text="Live Activity",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 16, "bold")
        ).pack(anchor="w", padx=18, pady=(18, 6))

        tk.Label(
            parent,
            text="A colorful feed of what is happening right now",
            fg=SUBTEXT,
            bg=PANEL,
            font=("Helvetica", 10)
        ).pack(anchor="w", padx=18, pady=(0, 16))

        activities = [
            ("Lamp login completed", "#22c55e"),
            ("Particle dashboard initialized", "#3b82f6"),
            ("New idea generated", "#ec4899"),
            ("Workspace theme synced", "#a855f7"),
            ("Creative mode activated", "#f59e0b"),
        ]

        for text, color in activities:
            row = tk.Frame(parent, bg=PANEL_2, height=48)
            row.pack(fill="x", padx=18, pady=7)
            row.pack_propagate(False)

            tk.Canvas(row, width=18, height=18, bg=PANEL_2, highlightthickness=0)\
                .pack(side="left", padx=(14, 10), pady=15)
            dot_canvas = row.winfo_children()[-1]
            dot_canvas.create_oval(3, 3, 15, 15, fill=color, outline="")

            tk.Label(
                row,
                text=text,
                fg=TEXT,
                bg=PANEL_2,
                font=("Helvetica", 11)
            ).pack(side="left", pady=13)

    def build_quick_actions(self, parent):
        tk.Label(
            parent,
            text="Quick Actions",
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 16, "bold")
        ).pack(anchor="w", padx=18, pady=(18, 8))

        tk.Label(
            parent,
            text="Tap something fun",
            fg=SUBTEXT,
            bg=PANEL,
            font=("Helvetica", 10)
        ).pack(anchor="w", padx=18, pady=(0, 16))

        buttons = [
            ("Launch Idea", "#3b82f6"),
            ("Generate Report", "#22c55e"),
            ("Open Messages", "#ec4899"),
            ("Switch Theme", "#a855f7"),
        ]

        for label, color in buttons:
            btn = tk.Button(
                parent,
                text=label,
                bg=color,
                fg="white",
                relief="flat",
                font=("Helvetica", 11, "bold"),
                cursor="hand2",
                pady=12,
                command=lambda name=label: self.show_action_popup(name)
            )
            btn.pack(fill="x", padx=18, pady=8)

    def create_stat_card(self, parent, title, value, glow):
        card = tk.Frame(parent, bg=PANEL, height=110)
        card.pack_propagate(False)

        top = tk.Frame(card, bg=PANEL)
        top.pack(fill="both", expand=True, padx=16, pady=14)

        tk.Label(
            top,
            text=title,
            fg=SUBTEXT,
            bg=PANEL,
            font=("Helvetica", 10, "bold")
        ).pack(anchor="w")

        tk.Label(
            top,
            text=value,
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 24, "bold")
        ).pack(anchor="w", pady=(8, 0))

        glow_bar = tk.Frame(card, bg=glow, height=4)
        glow_bar.pack(fill="x", side="bottom")

        return card

    # -----------------------------
    # PAGE SWITCHING
    # -----------------------------
    def switch_page(self, name):
        self.current_page = name
        self.page_title.config(text=name)

        subtitles = {
            "Dashboard": "A bold and colorful dashboard experience",
            "Analytics": "Track numbers, trends, and creative momentum",
            "Projects": "Organize your work and big ideas",
            "Messages": "Chats, alerts, and collaboration updates",
            "Settings": "Tune your experience and make it yours",
        }
        self.page_subtitle.config(text=subtitles.get(name, ""))

        for item, btn in self.nav_buttons.items():
            btn.config(fg=TEXT if item == name else SUBTEXT, bg="#0b1220")

        if name == "Dashboard":
            self.build_dashboard_content()
        else:
            self.build_placeholder_page(name)

    def build_placeholder_page(self, page_name):
        self.clear_main_content()

        self.content_frame = tk.Frame(self.main, bg=BG)
        self.content_frame.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        panel = tk.Canvas(self.content_frame, bg="#0b1020", highlightthickness=0)
        panel.pack(fill="both", expand=True)

        colors = ["#3b82f6", "#ec4899", "#22c55e", "#f59e0b", "#a855f7", "#06b6d4"]
        for _ in range(16):
            x1 = random.randint(0, 900)
            y1 = random.randint(0, 520)
            size = random.randint(80, 180)
            panel.create_oval(
                x1, y1, x1 + size, y1 + size,
                fill=random.choice(colors),
                outline=""
            )

        panel.create_rectangle(0, 0, 920, 580, fill="", outline="")

        panel.create_text(
            460, 190,
            text=page_name,
            fill="white",
            font=("Helvetica", 34, "bold")
        )
        panel.create_text(
            460, 250,
            text=f"This {page_name.lower()} page is ready for your next feature.",
            fill="#e5e7eb",
            font=("Helvetica", 14)
        )
        panel.create_text(
            460, 310,
            text="You can add charts, tables, forms, chat, reports, AI widgets, or settings here.",
            fill=ACCENT,
            font=("Helvetica", 12, "bold")
        )

    # -----------------------------
    # FUN INTERACTIONS
    # -----------------------------
    def show_action_popup(self, action_name):
        popup = tk.Toplevel(self.root)
        popup.title(action_name)
        popup.geometry("360x180")
        popup.configure(bg=PANEL)
        popup.resizable(False, False)

        tk.Label(
            popup,
            text=action_name,
            fg=TEXT,
            bg=PANEL,
            font=("Helvetica", 20, "bold")
        ).pack(pady=(28, 12))

        tk.Label(
            popup,
            text="This is where your real feature can open next.",
            fg=SUBTEXT,
            bg=PANEL,
            font=("Helvetica", 11)
        ).pack(pady=6)

        tk.Button(
            popup,
            text="Close",
            bg=ACCENT,
            fg="black",
            relief="flat",
            font=("Helvetica", 10, "bold"),
            command=popup.destroy,
            cursor="hand2"
        ).pack(pady=20)

    def flash_message(self):
        popup = tk.Toplevel(self.root)
        popup.title("Magic Lamp Mode")
        popup.geometry("420x220")
        popup.configure(bg="#0b1020")
        popup.resizable(False, False)

        tk.Label(
            popup,
            text="✨ Magic Lamp Activated",
            fg=TEXT,
            bg="#0b1020",
            font=("Helvetica", 22, "bold")
        ).pack(pady=(28, 12))

        tk.Label(
            popup,
            text="Your workspace is alive.\nNow build something unforgettable.",
            fg="#d1d5db",
            bg="#0b1020",
            font=("Helvetica", 12),
            justify="center"
        ).pack(pady=8)

        tk.Button(
            popup,
            text="Awesome",
            bg=ACCENT,
            fg="black",
            relief="flat",
            font=("Helvetica", 10, "bold"),
            command=popup.destroy,
            cursor="hand2"
        ).pack(pady=20)

    # -----------------------------
    # PARTICLE ANIMATION
    # -----------------------------
    def animate_dashboard_particles(self):
        if not hasattr(self, "hero_canvas"):
            self.root.after(100, self.animate_dashboard_particles)
            return

        # create particles once
        if not self.particles:
            colors = ["#22c55e", "#3b82f6", "#f59e0b", "#ec4899", "#06b6d4", "#a855f7"]
            for _ in range(18):
                x = random.randint(50, 850)
                y = random.randint(25, 145)
                size = random.randint(6, 12)
                pid = self.hero_canvas.create_oval(
                    x, y, x + size, y + size,
                    fill=random.choice(colors),
                    outline=""
                )
                self.particles.append({
                    "id": pid,
                    "dx": random.uniform(-1.2, 1.2),
                    "dy": random.uniform(-0.5, 0.5)
                })

        for p in self.particles:
            if not hasattr(self, "hero_canvas"):
                break
            self.hero_canvas.move(p["id"], p["dx"], p["dy"])
            coords = self.hero_canvas.coords(p["id"])
            if not coords:
                continue
            if coords[0] <= 0 or coords[2] >= 920:
                p["dx"] *= -1
            if coords[1] <= 0 or coords[3] >= 170:
                p["dy"] *= -1

        self.root.after(35, self.animate_dashboard_particles)


if __name__ == "__main__":
    root = tk.Tk()
    app = LampLoginApp(root)
    root.mainloop()
