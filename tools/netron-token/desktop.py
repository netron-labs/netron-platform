import tkinter as tk
from theme import setup
from tkinter import ttk, messagebox, filedialog
import json
from decimal import Decimal
from token_cost import cost, batch_cost, compare_costs, __version__

def main():
    root=tk.Tk()
    setup(root, "Netron Token "+__version__, "680x740")
    frame=ttk.Frame(root,padding=24)
    frame.pack(fill="both",expand=True)
    ttk.Label(frame,text="Netron Token",style="Title.TLabel").pack(anchor="w")
    fields=[]
    for label, default in [("Input tokens","1000000"),("Output tokens","500000"),("Input price / million","2"),("Output price / million","4"),("Cached input tokens","0"),("Cached price / million (optional)","")]:
        ttk.Label(frame,text=label).pack(anchor="w",pady=(7,0))
        var=tk.StringVar(value=default)
        ttk.Entry(frame,textvariable=var).pack(fill="x")
        fields.append(var)
    result=tk.StringVar(value="Total: —")
    detail=tk.StringVar(value="Prices are supplied by you; no live pricing.")
    def calculate(batch=False):
        try:
            i,o,ir,orr,c,cr=[v.get() for v in fields]
            if batch:
                path=filedialog.askopenfilename(filetypes=[("JSON","*.json")])
                if not path:
                    return
                with open(path,encoding="utf-8") as f:
                    records=json.load(f, parse_float=Decimal)
                if not isinstance(records,list):
                    raise ValueError("Expected a JSON array")
                total=batch_cost(records,ir,orr,cr or None)
            else:
                total=cost(int(i),int(o),ir,orr,int(c),cr or None)
            result.set("Total: "+format(total,"f"))
            detail.set(f"{len(records)} usage records" if batch else f"Input: {int(i):,} · Output: {int(o):,} · Cached: {int(c):,}")
        except Exception as exc:
            result.set("Total: —")
            detail.set("Calculation failed; check your inputs.")
            messagebox.showerror("Netron Token",str(exc))
    def compare():
        path=filedialog.askopenfilename(filetypes=[("JSON","*.json")])
        if not path:
            return
        try:
            with open(path,encoding="utf-8") as f:
                schedules=json.load(f)
            if not isinstance(schedules,dict) or not schedules:
                raise ValueError("Expected a nonempty object of model pricing schedules")
            ranked=compare_costs(int(fields[0].get()),int(fields[1].get()),schedules,int(fields[4].get()))
            window=tk.Toplevel(root)
            setup(window, "Model cost comparison", "640x440")
            tree=ttk.Treeview(window,columns=("model","cost"),show="headings")
            tree.heading("model",text="Model")
            tree.heading("cost",text="Total cost")
            for name, amount in ranked:
                tree.insert("", "end", values=(name,format(amount,"f")))
            tree.column("model", width=360)
            tree.column("cost", width=180, anchor="e")
            scrollbar=ttk.Scrollbar(window, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            scrollbar.pack(side="right",fill="y",pady=12)
            tree.pack(fill="both",expand=True,padx=12,pady=12)
        except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
            messagebox.showerror("Netron Token",str(exc))
    bar=ttk.Frame(frame)
    bar.pack(fill="x",pady=12)
    ttk.Button(bar,text="Calculate",command=calculate,style="Accent.TButton").pack(side="left")
    ttk.Button(bar,text="Import batch JSON",command=lambda:calculate(True)).pack(side="left",padx=8)
    ttk.Button(bar,text="Compare models",command=compare).pack(side="left")
    ttk.Label(frame,textvariable=result,style="Result.TLabel").pack(anchor="w")
    ttk.Label(frame,textvariable=detail,style="Muted.TLabel").pack(anchor="w",pady=8)
    def copy_result():
        if result.get() == "Total: —":
            return
        root.clipboard_clear()
        root.clipboard_append(result.get())
        detail.set("Result copied to clipboard.")
    ttk.Button(frame,text="Copy result",command=copy_result).pack(anchor="w")
    root.bind("<Return>", lambda event: calculate())
    root.mainloop()

if __name__ == "__main__":
    main()
