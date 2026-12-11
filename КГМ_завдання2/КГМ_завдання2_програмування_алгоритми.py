import tkinter as tk
root = tk.Tk()
root.geometry("960x540")
canvas = tk.Canvas(root, width=960, height=540, bg="white")
canvas.pack()
def mirror(x,y):
    return x,540-y
def paint(FileName):
    with open(f"{FileName}", "r", encoding="utf=8")as f:
        r =2
        for line in f:
            update = line.strip()
            if not update:
                continue
            part = line.split()
            x = float(part[0])
            y = float(part[1])
            xx,yy = mirror(x,y)
            canvas.create_oval(xx-r,yy-r,xx+r,yy+r, fill="black", outline="black")
            
paint(r"E:\универ\DS8.txt")
            
    

root.mainloop()