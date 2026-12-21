"""Local project review and Markdown export."""
import tkinter as tk
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from context import build, __version__
from theme import setup


def patterns(value):
    return [x.strip() for x in value.split(",") if x.strip()]


def preview_lines(bundle):
    """Use block lengths so Markdown headings inside source cannot steal focus."""
    offset, line = 0, 1
    lines = {}
    for index, (_, size, state) in enumerate(bundle.files):
        if state == "Included":
            lines[str(index)] = line
            line += bundle.markdown.count("\n", offset, offset + size)
            offset += size
    return lines


class App:
    def __init__(self, root):
        self.root = root
        setup(root, "Netron Context " + __version__, "1120x730")
        root.minsize(800, 530)
        self.pool = ThreadPoolExecutor(max_workers=1)
        self.omitted = set()
        self.busy = False
        self.bundle = None
        self.folder, self.budget, self.include, self.exclude = self.inputs = [
            tk.StringVar(value=x) for x in ("", "100000", "", "")]
        page = ttk.Frame(root, padding=18)
        page.pack(fill="both", expand=True)
        top = ttk.Frame(page)
        top.pack(fill="x")
        ttk.Label(top, text="Netron Context", style="Title.TLabel").pack(side="left")
        ttk.Label(top, text=f"LOCAL   /   {__version__}", style="Section.TLabel").pack(side="right")
        form = ttk.Frame(page)
        form.pack(fill="x", pady=10)
        form.columnconfigure((0, 1), weight=1, uniform="col")
        self.entries = []
        for i, (label, var, row, col) in enumerate([
            ("Project folder", self.folder, 0, 0), ("Character limit", self.budget, 2, 2),
            ("Include   ·   *.py, *.md", self.include, 2, 0),
            ("Exclude   ·   tests/*", self.exclude, 2, 1)
        ]):
            ttk.Label(form, text=label, style="Muted.TLabel").grid(row=row, column=col, sticky="w")
            entry = ttk.Entry(form, textvariable=var, width=14)
            entry.grid(row=row+1, column=col, columnspan=2 if i == 0 else 1,
                       padx=(0, 8), pady=(3, 6), sticky="ew")
            self.entries.append(entry)
            var.trace_add("write", self.invalidate)
        self.browse = ttk.Button(form, text="Browse…", command=self.choose)
        self.browse.grid(row=1, column=2, sticky="ew", padx=(0, 8))
        bar = ttk.Frame(page)
        bar.pack(fill="x")
        self.scan = ttk.Button(bar, text="Generate", command=self.generate, style="Accent.TButton")
        self.scan.pack(side="left")
        self.reset = ttk.Button(bar, text="Restore files", command=self.restore, state="disabled")
        self.reset.pack(side="left", padx=8)
        self.save = ttk.Button(bar, text="Save Markdown", command=self.save_file, state="disabled")
        self.save.pack(side="right")
        self.copy = ttk.Button(bar, text="Copy", command=self.copy_text, state="disabled")
        self.copy.pack(side="right", padx=8)
        self.stats = tk.StringVar(value="Choose a folder to start")
        ttk.Label(page, textvariable=self.stats, style="Section.TLabel").pack(anchor="w", pady=(12, 4))
        self.meter = ttk.Progressbar(page)
        self.meter.pack(fill="x")
        self.status = tk.StringVar(value="Review the preview for secrets before sharing.")
        ttk.Label(page, textvariable=self.status, style="Muted.TLabel").pack(side="bottom", anchor="w")
        panes = ttk.Panedwindow(page, orient="horizontal")
        panes.pack(fill="both", expand=True, pady=10)
        left, right = ttk.Frame(panes), ttk.Frame(panes)
        panes.add(left, weight=2)
        panes.add(right, weight=3)
        ttk.Label(left, text="Select to preview  ·  Space to toggle").pack(anchor="w", pady=4)
        self.tree = ttk.Treeview(left, columns=("path", "size", "state"), show="headings",
                                 selectmode="browse", height=5)
        for key, label, width in [("path", "Path", 170), ("size", "Chars", 75), ("state", "Status", 90)]:
            self.tree.heading(key, text=label)
            self.tree.column(key, width=width, stretch=key == "path")
        self.tree.tag_configure("Budget", foreground="#ffc77d")
        self.tree.tag_configure("Off", foreground="#94a4bc")
        self.tree.bind("<Double-1>", lambda e: self.toggle(self.tree.identify_row(e.y)))
        self.tree.bind("<space>", lambda e: self.toggle(self.tree.focus()))
        ttk.Label(right, text="Markdown   ·   Review before sharing").pack(anchor="w", pady=4)
        self.output = tk.Text(right, width=32, height=5, wrap="none", bg="#192332", fg="#e4eaf3",
                              font=("Consolas", 11), relief="flat", highlightthickness=0, padx=12, pady=10, state="disabled")
        self.output.tag_configure("current", background="#225a60", foreground="#aeffea")
        self.tree.bind("<<TreeviewSelect>>", self.jump)
        for parent, widget in [(left, self.tree), (right, self.output)]:
            for axis, side, fill in [("x", "bottom", "x"), ("y", "right", "y")]:
                sb = ttk.Scrollbar(parent, orient="horizontal" if axis == "x" else "vertical",
                                   command=getattr(widget, axis+"view"))
                widget.configure(**{axis+"scrollcommand": sb.set})
                sb.pack(side=side, fill=fill)
            widget.pack(fill="both", expand=True)
        root.update_idletasks()
        root.minsize(max(800, bar.winfo_reqwidth() + 40), max(530, page.winfo_reqheight() - 80))
        root.bind("<Control-Return>", lambda e: self.generate())

    def jump(self, event=None):
        self.output.tag_remove("current", "1.0", "end")
        selected = self.tree.selection()
        if not self.bundle or not selected:
            return
        line = self.lines.get(selected[0])
        if line:
            self.output.tag_add("current", f"{line}.0", f"{line}.end")
            self.output.yview(f"{line}.0")
            self.output.xview_moveto(0)

    def choose(self):
        path = filedialog.askdirectory()
        if path:
            self.folder.set(path)

    def invalidate(self, *args):
        if args and args[0] == str(self.folder):
            self.omitted.clear()
            self.reset.configure(state="disabled")
        self.bundle = None
        self.save.configure(state="disabled")
        self.copy.configure(state="disabled")
        self.stats.set("Generate to update the preview")
        self.meter.configure(value=0)
        self.tree.delete(*self.tree.get_children())
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self.status.set("Review the preview for secrets before sharing.")

    def toggle(self, item):
        if item and not self.busy and self.bundle:
            name = self.bundle.files[int(item)][0]
            self.omitted.symmetric_difference_update({name})
            self.generate()

    def restore(self):
        self.omitted.clear()
        self.generate()

    def generate(self):
        if self.busy:
            return
        folder, limit, inc, exc = (var.get() for var in self.inputs)
        if not folder.strip() or not limit.isdecimal() or len(limit) > 10 or int(limit) < 1:
            messagebox.showerror("Netron Context", "Choose a folder and a positive character limit.")
            return
        position = self.tree.yview()[0]
        self.invalidate()
        self.busy = True
        controls = [*self.entries, self.scan, self.browse]
        for widget in controls + [self.reset]:
            widget.configure(state="disabled")
        self.stats.set("Scanning local files…")
        future = self.pool.submit(build, folder, int(limit), patterns(inc), patterns(exc),
                                  self.omitted.copy())

        def finish():
            if not future.done():
                self.root.after(40, finish)
                return
            self.busy = False
            for widget in controls:
                widget.configure(state="normal")
            self.reset.configure(state="normal" if self.omitted else "disabled")
            try:
                bundle = future.result()
            except Exception as exc:
                self.stats.set("Scan failed")
                messagebox.showerror("Netron Context", str(exc))
                return
            self.lines = preview_lines(bundle)
            self.bundle = bundle
            for index, (path, size, state) in enumerate(bundle.files):
                self.tree.insert("", "end", iid=str(index), values=(path, size or "—", state), tags=(state,))
            self.tree.yview_moveto(position)
            self.output.configure(state="normal")
            self.output.insert("1.0", bundle.markdown)
            self.output.configure(state="disabled")
            used = len(bundle.markdown)
            count = sum(state == "Included" for _, _, state in bundle.files)
            self.meter.configure(value=100 * used / bundle.budget)
            self.stats.set(f"{count:,} files   /   {used:,} of {bundle.budget:,} characters")
            self.status.set("Skipped   ·   " + "    ".join(
                f"{k} {bundle.skipped[k]}" for k in ("budget", "protected", "filtered", "unreadable")))
            if used:
                self.copy.configure(state="normal")
                self.save.configure(state="normal")

        finish()

    def copy_text(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.bundle.markdown)
        self.status.set("Copied to clipboard")

    def save_file(self):
        path = filedialog.asksaveasfilename(defaultextension=".md", filetypes=[("Markdown", "*.md")])
        if path:
            try:
                Path(path).write_text(self.bundle.markdown, encoding="utf-8", newline="\n")
                self.status.set("Saved " + Path(path).name)
            except OSError as exc:
                messagebox.showerror("Save failed", str(exc))


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
