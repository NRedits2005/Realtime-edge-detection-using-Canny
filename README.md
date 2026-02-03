# Real-time Canny (OpenCV)

Quickly run a real-time Canny edge detector with live trackbars to tune thresholds.

## ✅ Files added
- `canny_realtime.py` — main script
- `requirements.txt` — packages to install

## 🚀 Install (Windows)
1. Create/activate virtual env (recommended):
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   py -m pip install -r requirements.txt
   ```

> **Note:** `pip install cv2` will fail. Use `opencv-python` (above) or `conda install -c conda-forge opencv`.

## ▶️ Run
- Open default webcam:
  ```powershell
  py canny_realtime.py --show-fps
  ```
- Use a file or specific camera index:
  ```powershell
  py canny_realtime.py --source 1
  py canny_realtime.py --source "path\to\video.mp4"
  ```

## ⌨️ Controls
- `SPACE` / `p` — pause/resume
- `s` — save frame to `./captures/`
- `q` / `ESC` — quit
- `r` — reset trackbars
- `c` — toggle color/edge preview

## ⚠️ Troubleshooting
- If "cannot open source": check camera permissions, try different camera index (0..3), or test with a video file.
- Verify installation:
  ```powershell
  py -c "import cv2; print(cv2.__version__)"
  ```
- If webcam is blank in Windows, try `--source 0` or close other apps using the camera.

---
If you want, I can: (a) run the install command in your workspace terminal, (b) add a VS Code debug config, or (c) adapt this to save a live MP4 with timestamped filenames.