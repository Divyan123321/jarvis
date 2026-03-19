import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from ctypes import cast, POINTER
import time

# initialize webcam
cap=cv2.VideoCapture(1)
cap.set(3, 1280)
cap.set(4, 720)

# intitalize hand detectors
detector=HandDetector(detectionCon=0.8, maxHands=1)


# face  detector
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')  

# setup pycaw for system volume
devices=AudioUtilities.GetSpeakers()
interface=devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume=cast(interface, POINTER(IAudioEndpointVolume))

volRange=volume.GetVolumeRange()
minVol=volRange[0]
maxVol=volRange[1]

# flags and variable
volume_mode=False
last_toggle_time=0
cooldown=2
last_vol=None

while True:
    success, img=cap.read()
    if not success:
        break
    # find hands
    hands, img=detector.findHands(img)
    gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray, 1.3, 5)


    if hands:
        hand=hands[0]
        lmList=hand["lmList"]
        # so thsi si a but shrt way to ather than before where i replaced ti with [] well it jsuyt tells that
        # take the index one adn then just take the x and
        #  why istead fo giving it the x and y differentyl as zero adn one
        x1, y1=lmList[8][:2]
        x2, y2=lmList[4][:2]

        # thumbs tip is i guess 4 and index tip is i think 8 so lets continue

        ix, iy=lmList[8][0], lmList[8][1]

        # drawing circles and lines
        cv2.circle(img, (x1,y1), 10, (0, 255, 0), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 255), 3)
        
        for (x, y, w, h) in faces:
            ear_right=(x+w,y+h//2)
            cv2.circle(img, ear_right, 10, (255,0, 0), cv2.FILLED)

            # distance between ear and right ear
            ear_dis=np.hypot(x1-ear_right[0], y1-ear_right[1])

            # toggle mode fi finger si near
            if ear_dis<80 and (time.time()-last_toggle_time>cooldown):
                volume_mode=not volume_mode
                last_toggle_time=time.time()

        if volume_mode:
            length=np.hypot(x2-x1,y2-y1)
            vol=np.interp(length, [20,200],[minVol, maxVol])
            volume.SetMasterVolumeLevel(vol, None)
            last_vol=vol

            # visual feedback
            vol_percent=int(np.interp(length, [20,200], [0,100]))
            cv2.putText(img, f'volume:{vol_percent}%', (50,100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
            cv2.putText(img, "Mode: ACTIVE", (50, 160),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        

        else:
        # visual feedback
            cv2.putText(img, "mode:INACTIVE", (50,100),
                         cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 2)
        
    else:
        # if hands nto deteted ro stops detecting jsut keep the last volume present there
        if last_vol is not None:
            volume.SetMasterVolumeLevel(last_vol, None)
        

    cv2.imshow("Jarvis Volume Control", img)     
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break 

cap.release()
cv2.destroyAllWindows()


