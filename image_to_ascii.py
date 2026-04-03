from tkinter import messagebox
from PIL import Image
import numpy as np
import tkinter as tk
from tkinter import filedialog

# ---------------- IMAGE PROCESSING ----------------

def open_file():
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp"), ("All files", "*.*")]
    )
    return file_path 

im = Image.open(open_file()).convert("L")

# img_resized = im.resize((100,150), Image.LANCZOS)
# Note resize values has to be integers
img_resized = im.resize((int(im.width*0.5),int(im.height*0.5)), Image.LANCZOS) # change im.width and im.heigh with custom values for custom resize
a = np.asarray(img_resized)

chars = [
    (230, '@'), (210, '$'), (190, '%'), (170, '#'),
    (150, '^'), (140, '*'), (130, '+'), (110, '='),
    (100, '+'), (90, '-'), (70, ':'), (50, '.'),
    (30, '"'), (10, "'"), (0, ' ')
] # You could add more custom ascii characters for more detail



ans = []
for row in a:
    val = []
    for p in row:
        for threshold, ch in chars:
            if p > threshold:
                val.append(ch)
                break
    ans.append(''.join(val))

ascii_img = "\n".join(ans)

# ---------------- TKINTER WINDOW ----------------
root = tk.Tk()
root.title("ASCII Art Viewer")
root.geometry("1200x1000") 
root.configure(bg="black")

font_size = 3

text = tk.Text(
    root,
    font=("Courier", font_size),  
    bg="black",
    fg="white",
    insertbackground="white"
)

text.pack(fill="both", expand=True)

text.insert("1.0", ascii_img)
text.config(state="disabled")

# ---------------- ZOOM FUNCTIONS ----------------
def zoom_in():
    global font_size
    font_size += 1
    text.config(font=("Courier", font_size))

def zoom_out():
    global font_size
    if font_size > 2:
        font_size -= 1
        text.config(font=("Courier", font_size))

def save():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        title="Save ASCII Art"
    )

    if not file_path:  
        return

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ascii_img)
        messagebox.showinfo("Saved", "ASCII art saved successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file:\n{e}")

# ---------------- BUTTONS ----------------
frame = tk.Frame(root, bg="black")
frame.pack()

btn_in = tk.Button(frame, text="Zoom +", command=zoom_in)
btn_in.pack(side="left", padx=5)

btn_out = tk.Button(frame, text="Zoom -", command=zoom_out)
btn_out.pack(side="left", padx=5)

btn_save = tk.Button(frame, text="Save", command=save)
btn_save.pack(side="left", padx=5)

root.mainloop()