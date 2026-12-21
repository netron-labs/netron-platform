"""Compare two user-defined price schedules against the same usage."""
import csv
from decimal import Decimal, InvalidOperation
import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path

from theme import setup
from token_cost import Usage, breakdown, load_usage, __version__


def amount(n):
    return format(n, ",f")


def budget_balance(value, plans):
    if not value.strip():
        return {}
    try:
        limit = Decimal(value.strip())
        if not limit.is_finite() or limit < 0 or abs(limit.adjusted()) > 100:
            raise InvalidOperation
    except InvalidOperation as exc:
        raise ValueError("Enter a valid non-negative budget or leave it blank.") from exc
    return {key: limit - charges.total for key, charges in plans.items()}


class App:
    def __init__(self, root):
        self.root = root
        setup(root, "Netron Token " + __version__, "970x660")
        root.minsize(800, 560)
        page = ttk.Frame(root, padding=14)
        page.pack(fill="both", expand=True)
        title = ttk.Frame(page)
        title.pack(fill="x")
        ttk.Label(title, text="Netron Token", style="Title.TLabel").pack(side="left")
        self.budget = tk.StringVar()
        ttk.Entry(title, textvariable=self.budget, width=12).pack(side="right")
        ttk.Label(title, text="Budget (optional)", style="Muted.TLabel").pack(side="right", padx=8)
        self.budget.trace_add("write", self.changed)
        ttk.Label(page, text="Enter your own rates per million in the same currency. Blank cache rate uses input price.",
                  style="Muted.TLabel").pack(anchor="w", pady=(2, 5))
        form = ttk.Frame(page)
        form.pack(fill="x")
        form.columnconfigure((1, 2, 3), weight=1, uniform="column")
        for col, label in enumerate(("Usage & rates", "Input", "Output", "Cached input")):
            ttk.Label(form, text=label, style="Section.TLabel").grid(row=0, column=col, sticky="w", pady=4)
        self.fields = []
        self.records = None
        self.report = None
        self.compare = tk.BooleanVar()
        self.alt_entries = []
        for row, (label, values) in enumerate([
            ("Token counts", ("1000000", "500000", "0")),
            ("Plan A", ("2", "4", "")),
            ("Compare B", ("", "", "")),
        ], 1):
            if row == 3:
                widget = ttk.Checkbutton(form, text=label, variable=self.compare, command=self.refresh)
            else:
                widget = ttk.Label(form, text=label)
            widget.grid(row=row, column=0, sticky="w", padx=(0, 18))
            for col, default in enumerate(values, 1):
                var = tk.StringVar(value=default)
                self.fields.append(var)
                entry = ttk.Entry(form, textvariable=var, width=13)
                entry.grid(row=row, column=col, sticky="ew", padx=(0, 8), pady=2)
                if row == 3:
                    self.alt_entries.append(entry)
                var.trace_add("write", self.changed)
        bar = ttk.Frame(page)
        bar.pack(fill="x", pady=7)
        ttk.Button(bar, text="Calculate", command=self.refresh, style="Accent.TButton").pack(side="left")
        ttk.Button(bar, text="Import JSON / CSV", command=self.load).pack(side="left", padx=8)
        self.copy = ttk.Button(bar, text="Copy result", command=self.copy_result)
        self.copy.pack(side="right")
        self.save = ttk.Button(bar, text="Save report", command=self.save_report)
        self.save.pack(side="right", padx=8)
        self.source = tk.StringVar()
        self.total = tk.StringVar()
        self.delta = tk.StringVar()
        info = ttk.Frame(page)
        info.pack(fill="x")
        ttk.Label(info, textvariable=self.source, style="Muted.TLabel").pack(side="left")
        self.balance = ttk.Label(info, style="Section.TLabel")
        self.balance.pack(side="right")
        ttk.Label(page, textvariable=self.total, style="Result.TLabel").pack(anchor="w")
        ttk.Label(page, textvariable=self.delta, style="Section.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Style(root).configure("Treeview", rowheight=24)
        self.table = ttk.Treeview(page, columns=("part", "tokens", "A", "B"), show="headings", height=4)
        for key, label in zip(self.table["columns"], ("Cost breakdown", "Tokens", "Plan A", "Plan B")):
            anchor = "w" if key == "part" else "e"
            self.table.heading(key, text=label, anchor=anchor)
            self.table.column(key, width=135, anchor=anchor)
        self.table.tag_configure("total", foreground="#83e6ca", background="#223347")
        self.table.pack(fill="both", expand=True)
        root.update_idletasks()
        root.minsize(max(800, page.winfo_reqwidth()), max(560, page.winfo_reqheight()))
        root.bind("<Return>", lambda e: self.refresh())
        self.refresh()

    def changed(self, name, *_):
        if name in map(str, self.fields[:3]):
            self.records = None
        self.refresh()

    def refresh(self):
        compare = self.compare.get()
        for entry in self.alt_entries:
            entry.configure(state="normal" if compare else "disabled")
        self.report = None
        self.balance.configure(text="")
        self.table.delete(*self.table.get_children())
        self.source.set("Manual usage" if self.records is None else f"Imported   /   {self.records:,} records")
        self.table.configure(displaycolumns="#all" if compare else ("part", "tokens", "A"))
        values = [var.get().strip() for var in self.fields]
        plans = {}
        try:
            usage = Usage(*map(int, values[:3]))
            for name, offset in [("A", 3), ("B", 6)][:1 + int(compare)]:
                ir, out, cached = values[offset:offset+3]
                plans[name] = breakdown(usage, ir, out, cached or None)
            balances = budget_balance(self.budget.get(), plans)
        except ValueError as exc:
            self.total.set("—")
            self.delta.set("Use whole token counts." if not all(x.lstrip("+").isdigit() for x in values[:3])
                           else str(exc))
            self.copy.configure(state="disabled")
            self.save.configure(state="disabled")
            return
        self.copy.configure(state="normal")
        self.save.configure(state="normal")
        a = plans["A"].total
        self.total.set("Total   " + amount(a) if not compare else "Plan A   " + amount(a))
        self.report = dict(records=self.records if self.records is not None else 1,
                           usage=usage._asdict(), rates_per_million={},
                           costs={k: v.report() for k, v in plans.items()})
        if balances:
            self.report["budget"] = self.budget.get().strip()
            self.report["remaining"] = {key: format(n, "f") for key, n in balances.items()}
            summary = "     /     ".join(
                f"{key}   {amount(abs(n))} {'over' if n < 0 else 'left'}"
                for key, n in balances.items())
            self.balance.configure(text=summary, foreground="#ffc77d" if min(balances.values()) < 0 else "#83e6ca")
        for key, offset in zip(plans, (3, 6)):
            ir, out, cached = values[offset:offset+3]
            self.report["rates_per_million"][key] = dict(input=ir, output=out, cached=cached or ir)
        if compare:
            b = plans["B"].total
            self.report["savings_with_B"] = format(a - b, "f")
            verdict = "Same cost" if a == b else f"Plan {'B' if b < a else 'A'} saves {amount(abs(a-b))}"
            self.delta.set(f"Plan B   {amount(b)}      /      {verdict}")
        else:
            self.delta.set("Enable Compare B to price the same usage with another plan.")
        i, o, c = usage
        for label, count, key in [("Uncached input", i-c, "uncached"), ("Cached input", c, "cached"),
                                  ("Output", o, "output"), ("Total", i+o, "total")]:
            charges = [amount(getattr(plan, key)) for plan in plans.values()]
            self.table.insert("", "end", values=(label, f"{count:,}", *charges), tags=(key,))

    def load(self):
        path = filedialog.askopenfilename(filetypes=[("Usage", "*.json *.csv")])
        if not path:
            return
        try:
            usage, count = load_usage(path)
        except (OSError, ValueError, csv.Error) as exc:
            messagebox.showerror("Import failed", str(exc))
            return
        for field, value in zip(self.fields, usage):
            field.set(str(value))
        self.records = count
        self.refresh()

    def copy_result(self):
        self.root.clipboard_clear()
        text = "Total: " + self.report["costs"]["A"]["total"]
        if "B" in self.report["costs"]:
            text = self.total.get() + "\n" + self.delta.get()
        if "budget" in self.report:
            text += "\nBudget: " + self.report["budget"] + "   " + self.balance.cget("text")
        self.root.clipboard_append(text)
        self.source.set("Copied to clipboard")

    def save_report(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if path:
            try:
                Path(path).write_text(json.dumps(self.report, indent=2) + "\n", encoding="utf-8")
                self.source.set("Saved " + Path(path).name)
            except OSError as exc:
                messagebox.showerror("Save failed", str(exc))


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
