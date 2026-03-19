from cvzone.HandTrackingModule import HandDetector
import cv2

# initializing webcam
cap=cv2.VideoCapture(1)
cap.set(3, 1280)
cap.set(4, 720)


# inntializing hand detector
detector=HandDetector(detectionCon=0.8,maxHands=1)

while True:
    success, img=cap.read()
    if not success:
        break

    # finding hands
    hands, img=detector.findHands(img)

    if hands:
        hand=hands[0]
        fingers=detector.fingersUp(hand)
        print(f"Fingers Up:{fingers.count(1)}")

    cv2.imshow("Jarvis hand Tracking", img)

    # pressing q to exit 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destoryAllwindows