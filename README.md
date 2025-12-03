# ArUco Marker Visualizer

A full-screen web application that displays ArUco markers cycling incrementally through marker IDs at 1-second intervals.

## Features

- Full-screen ArUco marker display
- Auto-cycling through markers (1, 2, 3, ..., 1023, then loops back to 1)
- 1-second refresh interval
- Uses DICT_ARUCO_ORIGINAL dictionary (1024 markers, IDs 0-1023)
- Smooth transitions with image preloading
- No server required - runs entirely in the browser

## Prerequisites

- Python 3.x
- OpenCV with ArUco support (`opencv-contrib-python`)

## Setup

### 1. Generate Marker Images

First, generate all the ArUco marker images:

```bash
python3 generate_markers.py
```

Or if using a conda environment:

```bash
conda run -n your_env_name python3 generate_markers.py
```

This will create a `markers/` directory containing 1024 PNG images (marker_0.png through marker_1023.png).

### 2. Open the Website

Simply open `index.html` in any modern web browser:

```bash
# On Linux
xdg-open index.html

# On macOS
open index.html

# On Windows
start index.html
```

Or drag and drop `index.html` into your browser.

## Usage

Once opened, the website will:
- Display markers starting from ID 1
- Automatically cycle to the next marker every second
- Show the current marker ID at the bottom of the screen
- Loop back to marker 1 after reaching marker 1023

## Customization

You can modify the behavior by editing `index.html`:

- **Change refresh interval**: Edit `INTERVAL_MS` (in milliseconds)
- **Change marker range**: Edit `MAX_MARKER_ID`
- **Starting marker ID**: Change the initial `currentId` value
- **Marker size**: Edit the `max-width` and `max-height` CSS properties

To regenerate markers with different settings, edit `generate_markers.py`:

- **Marker resolution**: Change `marker_size` variable
- **ArUco dictionary**: Change the dictionary type in `getPredefinedDictionary()`

## File Structure

```
aruco_visualizer/
├── generate_markers.py    # Python script to generate marker images
├── markers/               # Generated marker images (1024 files)
│   ├── marker_0.png
│   ├── marker_1.png
│   └── ...
├── index.html             # Main web application
└── README.md             # This file
```

## Technical Details

- **Dictionary**: DICT_ARUCO_ORIGINAL (1024 markers)
- **Marker Size**: 800x800 pixels
- **Format**: PNG with white background
- **Display**: Scales to fit screen while maintaining aspect ratio
- **Performance**: Preloads upcoming images for smooth transitions

## License

Free to use for any purpose.
