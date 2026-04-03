# Live Video to ASCII Generator / Image to ASCII Generator

A real-time ASCII camera built with OpenCV, NumPy, and Tkinter. This application captures live video from your webcam and converts each frame into ASCII art with optimized performance.

### 🚀 Features
- ⚡ Real-time ASCII rendering (~30 FPS)
- 🧠 Vectorized pixel-to-ASCII mapping (no slow loops)
- 🎨 Custom brightness-to-character mapping
- 🔍 Zoom in/out controls
- 🖥️ Lightweight UI using Tkinter

### 🛠️ Technologies Used
- Python 3.11
- OpenCV (cv2)
- NumPy
- Tkinter 

### 📦 Installation
1. Clone this repository:
```
git clone https://github.com/chaanakyaaM/Live_video_to_ASCII.git
cd Live_video_to_ASCII
```
2. Create Virtual Environment:
```
python -m venv .venv

or 

uv init
```
3. Activate that environment:
```
.venv/scripts/activate
```

4. Install dependencies:
```
uv add opencv-python numpy pillow

or 

pip install opencv-python numpy pillow
```

Tkinter usually comes pre-installed with Python. If not, install it via your system package manager.

### ▶️ Usage
- For converting image to ascii
Run the script:
```
python image_to_ascii.py
```

- For converting Live video to ascii
Run the script:
```
python video_to_ascii.py
```

### ⚙️ How Live video to ASCII Works
1. Grayscale Conversion : Each webcam frame is converted to grayscale using OpenCV.

2. Resizing : The frame is resized while maintaining aspect ratio (adjusted for character height).

3. ASCII Mapping : A precomputed lookup table maps pixel brightness (0–255) to ASCII characters.
Uses NumPy vectorization for high performance.
4. Rendering :ASCII characters are combined into a string.
Displayed in a Tkinter Label widget.

### 🔤 ASCII Character Set

Characters are mapped from dark → light intensity:
```
@$%#^*+=+-:.' 
```
### 📈 Performance Optimization
- Lookup table for instant pixel conversion
- Fully vectorized NumPy operations
- Lightweight UI (Label instead of Text)
- ~30ms frame update loop 

### ⚙️ How Image to ASCII Works
1. Image Loading
- Uses tkinter.filedialog to select an image
- Converts the image to grayscale (L mode)
2. Pixel Processing
- Image is converted into a NumPy array
- Each pixel value (0–255) is mapped to a - character based on brightness
3. ASCII Mapping

Brightness thresholds:
```
(230, '@'), (210, '$'), (190, '%'), (170, '#'),
(150, '^'), (140, '*'), (130, '+'), (110, '='),
(100, '+'), (90, '-'), (70, ':'), (50, '.'),
(30, '"'), (10, "'"), (0, ' ')
```
4. Rendering
- ASCII characters are joined into lines
- Displayed using a Tkinter Text widget

### ⚠️ Notes
- Large images may take longer to process
- Font size is kept small by default for better detail
- Uses a Text widget (slower than Label but supports scrolling)