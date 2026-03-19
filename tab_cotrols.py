import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time

cap=cv2.VideoCapture(1)
cap.set(3, 1280)
cap.set(4, 720)

# hand detector
detector=HandDetector(detectionCon=0.8, maxHands=1)
last_action_time=0
cooldown=1.5

while True:
    success, img=cap.read()
    if not success:
        break

    hands, img=detector.findHands(img)

    if hands:
        hand=hands[0]
        fingers=detector.fingersUp(hand)

        # gestures rules
        # all fingers open then open new tab 
        if fingers==[1,1,1,1,1]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('ctrl','t')
                last_action_time=time.time()
                cv2.putText(img, "New Tab", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


        elif fingers==[0,0,0,0,0]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('ctrl','w')
                last_action_time=time.time()
                cv2.putText(img, "Close Tab", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


        elif fingers==[0,0,1,0,0]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('ctrl','tab')
                last_action_time=time.time()
                cv2.putText(img, "Next Tab", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


        elif fingers==[0,0,0,0,1]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('ctrl','shift','tab')
                last_action_time=time.time()
                cv2.putText(img, "Previous Tab", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


        elif fingers==[1,0,0,0,0]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('win','1')
                last_action_time=time.time()
                cv2.putText(img, "Open App 1", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


        elif fingers==[1,1,0,0,0]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('win','2')
                last_action_time=time.time()
                cv2.putText(img, "Open App 2", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)



        elif fingers==[1,1,1,0,0]:
            if time.time()-last_action_time>cooldown:
                pyautogui.hotkey('win','3')
                last_action_time=time.time()
                cv2.putText(img, "Open App 3", (50,100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)


    cv2.imshow("Jarvis Tab Control", img)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()






