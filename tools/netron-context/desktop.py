import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from context import export, __version__

def main():
    root = tk.Tk()
    root.title("Netron Context " + __version__)
    root.geometry("850x620")
    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)
    folder, budget, include, exclude = [tk.StringVar(value=v) for v in ("","100000","","")]
    ttk.Label(frame, text="Netron Context", font=("Segoe UI", 22)).pack(anchor="w")
    for label, var in [("Project folder",folder),("Character budget",budget),("Include patterns (comma separated)",include),("Exclude patterns (comma separated)",exclude)]:
        ttk.Label(frame,text=label).pack(anchor="w",pady=(8,0))
        ttk.Entry(frame,textvariable=var).pack(fill="x")
        if var is folder:
            ttk.Button(frame,text="Browse",command=lambda: folder.set(filedialog.askdirectory() or folder.get())).pack(anchor="w")
    output = tk.Text(frame, wrap="none", height=12)
    def patterns(var):
        return [s.strip() for s in var.get().split(",") if s.strip()]
    def generate():
        try:
            if not folder.get().strip():
                raise ValueError("Choose a project folder")
            result = export(folder.get(),int(budget.get()),patterns(include),patterns(exclude))
            output.delete("1.0","end")
            output.insert("1.0",result)
        except Exception as exc:
            messagebox.showerror("Netron Context",str(exc))
    def save():
        path = filedialog.asksaveasfilename(defaultextension=".md",filetypes=[("Markdown","*.md")])
        if path:
            try:
                Path(path).write_text(output.get("1.0","end-1c"),encoding="utf-8")
            except OSError as exc:
                messagebox.showerror("Save failed",str(exc))
    bar=ttk.Frame(frame)
    bar.pack(fill="x",pady=10)
    ttk.Button(bar,text="Generate",command=generate).pack(side="left")
    ttk.Button(bar,text="Save Markdown",command=save).pack(side="left",padx=8)
    ttk.Label(frame,text="Review output for secrets before sharing.").pack(anchor="w")
    output.pack(fill="both",expand=True)
    root.mainloop()

if __name__ == "__main__":
    main()
