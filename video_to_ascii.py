import cv2
import numpy as np
import tkinter as tk

# ---------------- PRECOMPUTED LOOKUP ----------------
# ascii chars based on intensity
ascii_chars = list("@$%#^*+=+-:.' ")

# brightness thresholds [0-225]
# Make sure len(ascii_chars) has to be equal to len(bins) for mapping the ascii characters appropriately
bins = np.array([230, 210, 190, 170, 150, 130, 110, 100, 90, 70, 50, 30, 10, 0])

# Create a 0-255 lookup table using your bins
# np.digitize returns the index of the bin each value belongs to
lookup = np.empty(256, dtype='<U1')
for i in range(256):
    # Find the first bin that i is greater than
    found = False
    for j, b in enumerate(bins):
        if i >= b:
            lookup[i] = ascii_chars[j]
            found = True
            break
    if not found:
        lookup[i] = " " # Fallback for very dark pixels

# ---------------- OPTIMIZED CONVERSION ----------------
def frame_to_ascii(frame, new_width=120):
    # Convert and Resize
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    new_height = int((h / w) * new_width * 0.5)
    resized = cv2.resize(gray, (new_width, new_height))

    ascii_array = lookup[resized]

    # Efficiently join into a single string for the UI
    return "\n".join(["".join(row) for row in ascii_array])

# ---------------- UI SETUP ----------------
root = tk.Tk()
root.title("Fast ASCII Camera")
root.configure(bg="black")

font_size = 8

label = tk.Label(
    root, 
    font=("Courier", font_size), 
    bg="black", 
    fg="white", 
    justify="left",
    anchor="nw"
)
label.pack(fill="both", expand=True)

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)

def update_frame():
    ret, frame = cap.read()
    if ret:
        frame = cv2.flip(frame, 1) 
        ascii_text = frame_to_ascii(frame)
        label.config(text=ascii_text)

    root.after(30, update_frame)

# ---------------- CONTROLS ----------------
def change_zoom(delta):
    global font_size
    font_size = max(2, font_size + delta)
    label.config(font=("Courier", font_size))

btn_frame = tk.Frame(root, bg="black")
btn_frame.pack(side="bottom", fill="x")

tk.Button(btn_frame, text="Zoom +", command=lambda: change_zoom(1)).pack(side="left", padx=5)
tk.Button(btn_frame, text="Zoom -", command=lambda: change_zoom(-1)).pack(side="left", padx=5)

def on_close():
    cap.release()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)

update_frame()
root.mainloop()