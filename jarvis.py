import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from ctypes import cast, POINTER
import time
import pyautogui

# -------------------------------
# Initialize webcam
# -------------------------------
cap = cv2.VideoCapture(1)  # change to 0 if using default camera
cap.set(3, 640)  # smaller resolution for faster processing
cap.set(4, 480)

# -------------------------------
# Initialize hand detector
# -------------------------------
detector = HandDetector(detectionCon=0.8, maxHands=1)

# -------------------------------
# Initialize Pycaw for volume
# -------------------------------
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
volRange = volume.GetVolumeRange()
minVol, maxVol = volRange[0], volRange[1]

# -------------------------------
# Face detector (for volume toggle)
# -------------------------------
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# -------------------------------
# Flags and variables
# -------------------------------
volume_mode = False
last_toggle_time = 0
last_action_time = 0
cooldown = 1.5
last_vol = None

# -------------------------------
# Main loop
# -------------------------------
while True:
    success, img = cap.read()
    if not success:
        break

    # Detect hands
    hands, img = detector.findHands(img)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # -------------------------------
    # Volume Control
    # -------------------------------
    if hands:
        hand = hands[0]
        lmList = hand["lmList"]

        # Thumb tip = 4, Index tip = 8
        x1, y1 = lmList[8][:2]  # index finger
        x2, y2 = lmList[4][:2]  # thumb

        # Draw circles & line
        cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 255), 3)

        # Detect distance to face to toggle volume mode
        for (x, y, w, h) in faces:
            ear_right = (x + w, y + h // 2)
            cv2.circle(img, ear_right, 10, (255, 0, 0), cv2.FILLED)
            ear_dis = np.hypot(x1 - ear_right[0], y1 - ear_right[1])

            if ear_dis < 80 and (time.time() - last_toggle_time > cooldown):
                volume_mode = not volume_mode
                last_toggle_time = time.time()

        # If volume mode active, control volume
        if volume_mode:
            length = np.hypot(x2 - x1, y2 - y1)
            vol = np.interp(length, [20, 200], [minVol, maxVol])
            volume.SetMasterVolumeLevel(vol, None)
            last_vol = vol

            vol_percent = int(np.interp(length, [20, 200], [0, 100]))
            cv2.putText(img, f'Volume: {vol_percent}%', (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
            cv2.putText(img, "Mode: ACTIVE", (50, 160),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        else:
            cv2.putText(img, "Mode: INACTIVE", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 2)
    else:
        # Keep last volume if hand not detected
        if last_vol is not None:
            volume.SetMasterVolumeLevel(last_vol, None)

    # -------------------------------
    # Gesture / Tab Control
    # -------------------------------
    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)

        # All fingers open → New Tab
        if fingers == [1, 1, 1, 1, 1] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('ctrl', 't')
            last_action_time = time.time()
            cv2.putText(img, "New Tab", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # All fingers closed → Close Tab
        elif fingers == [0, 0, 0, 0, 0] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('ctrl', 'w')
            last_action_time = time.time()
            cv2.putText(img, "Close Tab", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Index only → Next Tab
        elif fingers == [0, 0, 1, 0, 0] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('ctrl', 'tab')
            last_action_time = time.time()
            cv2.putText(img, "Next Tab", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Pinky only → Previous Tab
        elif fingers == [0, 0, 0, 0, 1] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('ctrl', 'shift', 'tab')
            last_action_time = time.time()
            cv2.putText(img, "Previous Tab", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Thumb only → Open App 1
        elif fingers == [1, 0, 0, 0, 0] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('win', '1')
            last_action_time = time.time()
            cv2.putText(img, "Open App 1", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Thumb + Index → Open App 2
        elif fingers == [1, 1, 0, 0, 0] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('win', '2')
            last_action_time = time.time()
            cv2.putText(img, "Open App 2", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        # Thumb + Index + Middle → Open App 3
        elif fingers == [1, 1, 1, 0, 0] and time.time() - last_action_time > cooldown:
            pyautogui.hotkey('win', '3')
            last_action_time = time.time()
            cv2.putText(img, "Open App 3", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    # -------------------------------
    # Display
    # -------------------------------
    cv2.imshow("Jarvis Volume & Tab Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
