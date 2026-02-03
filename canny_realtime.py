from __future__ import annotations
import argparse
import os
import time
from pathlib import Path

import cv2

DEFAULT_LOW = 50
DEFAULT_HIGH = 150
DEFAULT_BLUR = 3
WINDOW = "Canny — real-time"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def nothing(_=None):
    pass


def make_trackbar_window(win: str) -> None:
    cv2.namedWindow(win, cv2.WINDOW_NORMAL)
    cv2.createTrackbar("low", win, DEFAULT_LOW, 500, nothing)
    cv2.createTrackbar("high", win, DEFAULT_HIGH, 500, nothing)
    cv2.createTrackbar("blur", win, DEFAULT_BLUR, 31, nothing)  # kernel size (will be made odd)


def get_trackbar_values(win: str) -> tuple[int, int, int]:
    low = cv2.getTrackbarPos("low", win)
    high = cv2.getTrackbarPos("high", win)
    blur = cv2.getTrackbarPos("blur", win)
    # ensure blur is odd and >=1
    if blur < 1:
        blur = 1
    if blur % 2 == 0:
        blur += 1
    return low, high, blur


def main() -> None:
    parser = argparse.ArgumentParser(description="Real-time Canny edge detection (OpenCV)")
    parser.add_argument("--source", "-s", default="0", help="camera index (0) or video file path")
    parser.add_argument("--show-fps", action="store_true", help="overlay frames-per-second")
    parser.add_argument("--save", "-o", help="output video file (H264/MP4 may need extra codecs)")
    args = parser.parse_args()

    src = args.source
    # allow numeric camera index
    if src.isdigit():
        src = int(src)

    cap = cv2.VideoCapture(src, cv2.CAP_DSHOW if os.name == "nt" else 0)
    if not cap.isOpened():
        raise SystemExit(f"ERROR: cannot open source: {args.source}")

    make_trackbar_window(WINDOW)
    ensure_dir(Path("captures"))

    paused = False
    show_color = False
    last_save = 0

    # FPS smoothing
    fps = 0.0
    alpha = 0.9
    prev = time.time()

    fourcc = None
    out = None
    if args.save:
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        out = cv2.VideoWriter(args.save, fourcc, 30.0, (w, h), isColor=False)

    while True:
        if not paused:
            ret, frame = cap.read()
            if not ret:
                print("End of stream or cannot read frame")
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        low, high, blur = get_trackbar_values(WINDOW)
        blurred = cv2.GaussianBlur(gray, (blur, blur), 0)
        edges = cv2.Canny(blurred, low, high)

        display = edges if not show_color else cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

        # FPS
        now = time.time()
        dt = now - prev if now - prev > 0 else 1e-6
        prev = now
        fps = alpha * fps + (1.0 - alpha) * (1.0 / dt)
        if args.show_fps:
            cv2.putText(display, f"FPS: {fps:5.1f}", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        cv2.imshow(WINDOW, display)

        if out is not None:
            out.write(edges)

        key = cv2.waitKey(1) & 0xFF
        if key == 27 or key == ord("q"):
            break
        if key == ord(" ") or key == ord("p"):
            paused = not paused
        if key == ord("s"):
            fname = Path("captures") / f"capture_{int(time.time())}.png"
            save_img = frame if show_color else display
            cv2.imwrite(str(fname), save_img)
            last_save = time.time()
            print(f"Saved {fname}")
        if key == ord("r"):
            cv2.setTrackbarPos("low", WINDOW, DEFAULT_LOW)
            cv2.setTrackbarPos("high", WINDOW, DEFAULT_HIGH)
            cv2.setTrackbarPos("blur", WINDOW, DEFAULT_BLUR)
        if key == ord("c"):
            show_color = not show_color

    cap.release()
    if out is not None:
        out.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
