# ASCII Image Generator

Convert any image into ASCII art and view it inside a simple Tkinter GUI. This tool lets you load an image file and instantly transform it into ascii art.

### ✨ Features
- 🖼️ Load images (.png, .jpg, .jpeg, .webp)
- 🔤 Convert images to ASCII art
- 🔍 Zoom in/out for better readability
- 🖥️ Scrollable text display
- 🎨 Custom brightness-to-character mapping

### 📦 Installation

Install required dependencies:
```
pip install pillow numpy
```
### ▶️ Usage

Run the script:
```
python image_to_ascii.py
```

### ⚙️ How It Works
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