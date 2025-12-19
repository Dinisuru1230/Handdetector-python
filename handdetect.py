import cv2 as cv
from cvzone import HandTrackingModule

cap = cv.VideoCapture(0)
detector = HandTrackingModule.HandDetector(detectionCon=0.8, maxHands=2)

while True:
    ret, img =  cap.read()
    hands, img =detector.findHands(img)
    
    cv.imshow("Hands Detected", img)

    if cv.waitKey(1) == ord('q'):
        break

cap.release()
cv.destroyAllWindows()

