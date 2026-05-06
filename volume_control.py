import cv2
import math
import numpy as np
import HandTrackingModule as htm
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Basic Camera Setup
wCam, hCam = 640, 480
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

# Apna custom module use kar rahe hain
detector = htm.HandDetector(detectionCon=0.7)

# Windows Audio Control (Pycaw) Setup
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))

# Volume ki range nikal rahe hain (Usually -65.0 to 0.0 hoti hai)
volRange = volume.GetVolumeRange() 
minVol = volRange[0]
maxVol = volRange[1]

vol = 0
volBar = 400
volPer = 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1) # Mirror effect
    
    # 1. Haath Dhoondho
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False)
    
    if len(lmList) != 0:
        # Thumb(4) aur Index(8) ke coordinates
        x1, y1 = lmList[4][1], lmList[4][2]
        x2, y2 = lmList[8][1], lmList[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        
        # Ungliyon par circles aur line draw karna
        cv2.circle(img, (x1, y1), 12, (0, 255, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 12, (0, 255, 255), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 255), 3)
        cv2.circle(img, (cx, cy), 12, (255, 0, 255), cv2.FILLED)
        
        # 2. Ungliyon ke beech ka Distance nikalna
        length = math.hypot(x2 - x1, y2 - y1)
        
        # Hand range approx 30 se 250 tak hoti hai
        # Us range ko hum Volume ki range mein convert kar rahe hain
        vol = np.interp(length, [30, 250], [minVol, maxVol])
        volBar = np.interp(length, [30, 250], [400, 150])
        volPer = np.interp(length, [30, 250], [0, 100])
        
        # 3. System Volume Change karna
        volume.SetMasterVolumeLevel(vol, None)
        
        # Agar ungliyan ekdum touch ho jayein toh circle green ho jayega (0% Volume)
        if length < 30:
            cv2.circle(img, (cx, cy), 12, (0, 255, 0), cv2.FILLED)
            
    # ==========================================
    # 🚀 SCI-FI VOLUME BAR HUD 🚀
    # ==========================================
    # Background Bar
    cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
    # Moving Bar
    cv2.rectangle(img, (50, int(volBar)), (85, 400), (0, 255, 0), cv2.FILLED)
    # Percentage Text
    cv2.putText(img, f'{int(volPer)} %', (40, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
    
    # AYRA Watermark
    cv2.putText(img, 'AYRA Volume Module Active', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    
    cv2.imshow("AYRA Volume Controller", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()