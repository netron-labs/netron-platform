import tkinter as tk
from tkinter import ttk

def setup(root, title, geometry):
    root.title(title)
    root.geometry(geometry)
    root.minsize(560, 520)
    root.configure(bg="#10151e")
    style=ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", background="#10151e", foreground="#e4eaf3", font=("Segoe UI", 10))
    style.configure("TEntry", fieldbackground="#202a39", foreground="#f2f5fa", insertcolor="white", padding=8)
    style.configure("TButton", background="#26364a", foreground="#f2f5fa", padding=(14,9), borderwidth=0)
    style.map("TButton", background=[("active","#36516c"),("disabled","#1c2532")])
    style.configure("Accent.TButton", background="#167b70", foreground="white")
    style.map("Accent.TButton", background=[("active","#209789"),("disabled","#26364a")])
    style.configure("Muted.TLabel", foreground="#a6b4c7")
    style.configure("Title.TLabel", font=("Segoe UI",24,"bold"))
    style.configure("Result.TLabel", foreground="#83e6ca", font=("Segoe UI",24,"bold"))
    style.configure("Treeview", background="#192332", fieldbackground="#192332",
                    foreground="#dae6f6", rowheight=29, borderwidth=0)
    style.map("Treeview", background=[("selected", "#225a60")])
    style.configure("Treeview.Heading", background="#26364a", foreground="#d3dfef",
                    padding=7, borderwidth=0)
    style.map("Treeview.Heading", background=[("active", "#36516c")])
    style.configure("Horizontal.TProgressbar", background="#54dabb",
                    troughcolor="#253348", borderwidth=0)
    style.configure("Section.TLabel", foreground="#83e6ca", font=("Segoe UI", 11, "bold"))
    style.configure("TCheckbutton", foreground="#e4eaf3", background="#10151e")
    style.map("TCheckbutton", background=[("active", "#26364a")])
    for widget in ("TEntry", "Treeview", "Horizontal.TProgressbar", "TScrollbar"):
        style.configure(widget, bordercolor="#34445b", darkcolor="#34445b", lightcolor="#34445b")
    style.map("TEntry", bordercolor=[("focus", "#54dabb")], fieldbackground=[("disabled", "#151e2b")])
    style.configure("TScrollbar", background="#36475e", troughcolor="#192332", arrowcolor="#b9d4ec")
    style.map("TScrollbar", background=[("active", "#536c88")])
