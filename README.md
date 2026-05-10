# jarvis

Computer vision experiments for controlling a desktop with hand gestures.

The scripts use OpenCV and `cvzone` hand tracking to detect finger positions from a webcam. Some scripts also use `pyautogui` for browser/app shortcuts and `pycaw` for Windows volume control.

## Scripts

- `Hand_Tracking.py` - Detects a hand and prints the number of raised fingers.
- `tab_cotrols.py` - Maps hand gestures to browser tab and app shortcuts.
- `volume_control.py` - Controls Windows system volume using thumb/index distance.
- `jarvis.py` - Combines gesture-based tab controls with volume mode behavior.

## Requirements

Install the main Python packages:

```bash
python -m pip install opencv-python cvzone numpy pyautogui pycaw comtypes
```

## Run

Use a webcam, then run the script you want:

```bash
python Hand_Tracking.py
python tab_cotrols.py
python volume_control.py
python jarvis.py
```

Press `q` in the OpenCV window to exit.

## Notes

The scripts currently open webcam index `1`. If your default camera is index `0`, update `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)`.
