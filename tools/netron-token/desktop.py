import tkinter as tk
from theme import setup
from tkinter import ttk, messagebox, filedialog
import json
from token_cost import cost, batch_cost, __version__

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
                    records=json.load(f)
                if not isinstance(records,list):
                    raise ValueError("Expected a JSON array")
                total=batch_cost(records,ir,orr,cr or None)
            else:
                total=cost(int(i),int(o),ir,orr,int(c),cr or None)
            result.set("Total: "+format(total,"f"))
            detail.set(f"{len(records)} usage records" if batch else f"Input: {int(i):,} · Output: {int(o):,} · Cached: {int(c):,}")
        except Exception as exc:
            messagebox.showerror("Netron Token",str(exc))
    bar=ttk.Frame(frame)
    bar.pack(fill="x",pady=12)
    ttk.Button(bar,text="Calculate",command=calculate,style="Accent.TButton").pack(side="left")
    ttk.Button(bar,text="Import batch JSON",command=lambda:calculate(True)).pack(side="left",padx=8)
    ttk.Label(frame,textvariable=result,style="Result.TLabel").pack(anchor="w")
    ttk.Label(frame,textvariable=detail,style="Muted.TLabel").pack(anchor="w",pady=8)
    ttk.Button(frame,text="Copy result",command=lambda:(root.clipboard_clear(),root.clipboard_append(result.get()))).pack(anchor="w")
    root.mainloop()

if __name__ == "__main__":
    main()
