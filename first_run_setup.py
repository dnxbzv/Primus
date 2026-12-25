"""
First-time setup - collects Gmail, an optional search key, and WhatsApp
contacts once, then saves them to config.json.
"""

import json
import math
import os
import sys
import tkinter as tk
from tkinter import messagebox

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(SCRIPT_DIR, "config.json")

tier = sys.argv[1] if len(sys.argv) > 1 else "gpu"
MODELS_BY_TIER = {
    "gpu": {"chat": "phi4-mini", "code": "qwen2.5-coder:3b"},
    "cpu": {"chat": "qwen2.5:1.5b", "code": "qwen2.5-coder:1.5b"},
}
if tier not in MODELS_BY_TIER:
    tier = "gpu"

BLUE = "#4A90D9"
ORANGE = "#FF8C42"
BG = "#0a0a0a"
PANEL_BG = "#151515"
FG = "#e8e8e8"
DIM = "#888888"


def _blend(hex1, hex2, t):
    def to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    r1, g1, b1 = to_rgb(hex1)
    r2, g2, b2 = to_rgb(hex2)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def run_setup():
    root = tk.Tk()
    root.title("PRIMUS - Setup")
    root.geometry("460x660")
    root.configure(bg=BG)

    header = tk.Canvas(root, width=460, height=96, bg=BG, highlightthickness=0)
    header.pack()
    cx, cy, r = 230, 48, 26
    for i in range(4, 0, -1):
        gr = r + i * 6
        shade = _blend(BLUE, BG, i / 5)
        header.create_oval(cx - gr, cy - gr, cx + gr, cy + gr, fill=shade, outline="")
    header.create_oval(cx - r, cy - r, cx + r, cy + r, fill=BLUE, outline="")
    hex_pts = []
    for i in range(6):
        theta = i * (math.pi / 3)
        hex_pts.append(cx + r * 0.55 * math.cos(theta))
        hex_pts.append(cy + r * 0.55 * math.sin(theta))
    header.create_polygon(hex_pts, outline=ORANGE, fill="", width=2)

    tk.Label(root, text="P R I M U S", fg="white", bg=BG,
              font=("Segoe UI", 20, "bold")).pack(pady=(2, 0))
    tk.Label(root, text="SYSTEM INITIALIZATION", fg=ORANGE, bg=BG,
              font=("Segoe UI", 9, "bold")).pack(pady=(0, 8))

    def section_label(text):
        tk.Label(root, text=text, fg=BLUE, bg=BG,
                  font=("Segoe UI", 9, "bold")).pack(pady=(10, 3))

    def hint(text):
        tk.Label(root, text=text, fg=DIM, bg=BG, font=("Segoe UI", 8)).pack()

    def styled_entry(parent, **kwargs):
        return tk.Entry(parent, bg=PANEL_BG, fg=FG, insertbackground=FG,
                          relief="flat", highlightthickness=1,
                          highlightbackground="#333333", highlightcolor=BLUE, **kwargs)

    section_label("GMAIL ADDRESS")
    gmail_entry = styled_entry(root, width=40)
    gmail_entry.pack(ipady=5)

    section_label("GMAIL APP PASSWORD")
    hint("16 characters - from myaccount.google.com/apppasswords")
    app_pw_entry = styled_entry(root, width=40, show="●")
    app_pw_entry.pack(ipady=5, pady=(3, 0))

    section_label("SEARCH KEY (OPTIONAL)")
    hint("free at tavily.com, 1,000 searches a month. Blank = Wikipedia + news only")
    tavily_entry = styled_entry(root, width=40)
    tavily_entry.pack(ipady=5, pady=(3, 0))

    section_label("WHATSAPP CONTACTS")
    hint("name, then number with country code - no spaces or plus sign")

    contacts_frame = tk.Frame(root, bg=BG)
    contacts_frame.pack(pady=(6, 0))
    contact_rows = []

    def add_contact_row():
        row = tk.Frame(contacts_frame, bg=BG)
        row.pack(pady=3)
        name_e = styled_entry(row, width=14)
        name_e.pack(side="left", padx=3, ipady=4)
        phone_e = styled_entry(row, width=18)
        phone_e.pack(side="left", padx=3, ipady=4)
        contact_rows.append((name_e, phone_e))

    for _ in range(2):
        add_contact_row()

    tk.Button(root, text="+ ADD CONTACT", command=add_contact_row,
              bg=BG, fg=BLUE, relief="flat", font=("Segoe UI", 8, "bold"),
              activebackground=BG, activeforeground=ORANGE, borderwidth=0).pack(pady=6)

    def save_and_close():
        gmail_user = gmail_entry.get().strip()
        gmail_pw = app_pw_entry.get().strip()

        if not gmail_user or "@" not in gmail_user:
            messagebox.showerror("Missing info", "Enter a real Gmail address.")
            return
        if not gmail_pw:
            messagebox.showerror("Missing info", "Enter your Gmail app password.")
            return

        contacts = {}
        for name_e, phone_e in contact_rows:
            name = name_e.get().strip().lower()
            phone = phone_e.get().strip()
            if name and phone:
                contacts[name] = phone

        config = {
            "gmail_user": gmail_user,
            "gmail_app_password": gmail_pw,
            "tavily_api_key": tavily_entry.get().strip(),
            "contacts": contacts,
            "websites": {"anime": "https://www.crunchyroll.com"},
            "chat_model": MODELS_BY_TIER[tier]["chat"],
            "code_model": MODELS_BY_TIER[tier]["code"],
        }
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)

        messagebox.showinfo("Online", "PRIMUS is ready.")
        root.destroy()

    tk.Button(root, text="ACTIVATE", command=save_and_close,
              bg=ORANGE, fg="black", font=("Segoe UI", 12, "bold"),
              relief="flat", padx=30, pady=8, activebackground="#ff9d5c",
              borderwidth=0).pack(pady=(12, 8))

    root.mainloop()


if __name__ == "__main__":
    run_setup()
