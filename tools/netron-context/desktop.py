import tkinter as tk
from concurrent.futures import ThreadPoolExecutor
from theme import setup
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from context import export, __version__

def main():
    root = tk.Tk()
    setup(root, "Netron Context " + __version__, "1050x760")
    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)
    folder, budget, include, exclude = [tk.StringVar(value=v) for v in ("","100000","","")]
    ttk.Label(frame, text="Netron Context", style="Title.TLabel").pack(anchor="w")
    for label, var in [("Project folder",folder),("Character budget",budget),("Include patterns (comma separated)",include),("Exclude patterns (comma separated)",exclude)]:
        ttk.Label(frame,text=label).pack(anchor="w",pady=(8,0))
        ttk.Entry(frame,textvariable=var).pack(fill="x")
        if var is folder:
            ttk.Button(frame,text="Browse",command=lambda: folder.set(filedialog.askdirectory() or folder.get())).pack(anchor="w")
    status = tk.StringVar(value="Ready · Local processing")
    preview = ttk.Frame(frame)
    output = tk.Text(preview, wrap="none", height=12, bg="#192332", fg="#e4eaf3", insertbackground="white", font=("Consolas",11), relief="flat", padx=12, pady=12)
    scroll = ttk.Scrollbar(preview, command=output.yview)
    output.configure(yscrollcommand=scroll.set)
    horizontal = ttk.Scrollbar(preview, orient="horizontal", command=output.xview)
    output.configure(xscrollcommand=horizontal.set, undo=True)
    horizontal.pack(side="bottom", fill="x")
    scroll.pack(side="right", fill="y")
    output.pack(side="left", fill="both", expand=True)
    def patterns(var):
        return [s.strip() for s in var.get().split(",") if s.strip()]
    executor = ThreadPoolExecutor(max_workers=1)
    def finish(future, limit):
        if not future.done():
            root.after(75, finish, future, limit)
            return
        try:
            result = future.result()
            output.delete("1.0", "end")
            output.insert("1.0", result)
            output.edit_reset()
            status.set(f"{len(result):,} / {limit:,} characters · {len(result)/limit:.1%} used")
        except Exception as exc:
            status.set("Generation failed")
            messagebox.showerror("Netron Context", str(exc))
        finally:
            generate_button.configure(state="normal")
            save_button.configure(state="normal")
            copy_button.configure(state="normal")
            progress.stop()

    def generate():
        try:
            if not folder.get().strip():
                raise ValueError("Choose a project folder")
            limit = int(budget.get())
            if limit < 1:
                raise ValueError("Budget must be positive")
            future = executor.submit(export, folder.get(), limit, patterns(include), patterns(exclude))
            generate_button.configure(state="disabled")
            save_button.configure(state="disabled")
            copy_button.configure(state="disabled")
            output.delete("1.0", "end")
            output.edit_reset()
            status.set("Scanning project locally…")
            progress.start(15)
            root.after(75, finish, future, limit)
        except Exception as exc:
            messagebox.showerror("Netron Context",str(exc))
    def save():
        if generate_button.instate(["disabled"]):
            return
        if not output.get("1.0", "end-1c").strip():
            messagebox.showinfo("Netron Context", "Generate a context bundle first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".md",filetypes=[("Markdown","*.md")])
        if path:
            try:
                Path(path).write_text(output.get("1.0","end-1c"),encoding="utf-8")
            except OSError as exc:
                messagebox.showerror("Save failed",str(exc))
    bar=ttk.Frame(frame)
    bar.pack(fill="x",pady=10)
    generate_button = ttk.Button(bar,text="Generate",command=generate,style="Accent.TButton")
    generate_button.pack(side="left")
    save_button = ttk.Button(bar,text="Save Markdown",command=save)
    save_button.pack(side="left",padx=8)
    ttk.Label(frame,text="Review output for secrets before sharing.").pack(anchor="w")
    copy_button = ttk.Button(bar,text="Copy",command=lambda: (root.clipboard_clear(),root.clipboard_append(output.get("1.0","end-1c"))))
    copy_button.pack(side="left")
    ttk.Label(frame,textvariable=status,style="Muted.TLabel").pack(anchor="w",pady=6)
    progress = ttk.Progressbar(frame, mode="indeterminate")
    progress.pack(fill="x", pady=4)
    preview.pack(fill="both",expand=True)
    root.bind("<Control-s>", lambda event: save())
    try:
        root.mainloop()
    finally:
        executor.shutdown(wait=False, cancel_futures=True)

if __name__ == "__main__":
    main()
