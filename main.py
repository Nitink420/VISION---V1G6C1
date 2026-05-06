import cv2
import pyautogui
import HandTrackingModule as htm  # Hamara custom module

# Basic settings
wCam, hCam = 640, 480
screen_width, screen_height = pyautogui.size()
smoothening = 5 
prev_x, prev_y = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

# Detector object create kar rahe hain
detector = htm.HandDetector(maxHands=1, detectionCon=0.8)
pyautogui.FAILSAFE = False 

while True:
    success, img = cap.read()
    if not success:
        break
        
    img = cv2.flip(img, 1) # Mirror effect
    
    # 1. Haath dhoondho
    img = detector.findHands(img, draw=True)
    lmList = detector.findPosition(img)
    
    if len(lmList) != 0:
        # Landmarks: Thumb(4), Index(8), Middle(12)
        x8, y8 = lmList[8][1], lmList[8][2]
        
        # Mapping camera to screen
        target_x = int(screen_width / wCam * x8)
        target_y = int(screen_height / hCam * y8)
        
        # 2. Movement check (Distance between Index and Middle finger)
        length_move, img, _ = detector.findDistance(8, 12, img, draw=False)
        
        # Agar ungliyan door hain -> Mouse hilega
        if length_move > 40:
            curr_x = prev_x + (target_x - prev_x) / smoothening
            curr_y = prev_y + (target_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y
            cv2.circle(img, (x8, y8), 10, (255, 0, 255), cv2.FILLED)
            
        # 3. Left Click (Distance between Index and Thumb)
        length_left_click, img, _ = detector.findDistance(8, 4, img, draw=False)
        if length_left_click < 30:
            cv2.circle(img, (x8, y8), 15, (0, 255, 0), cv2.FILLED)
            pyautogui.click()
            pyautogui.sleep(0.25)
            
        # 4. Right Click (Distance between Middle and Thumb)
        length_right_click, img, _ = detector.findDistance(12, 4, img, draw=False)
        if length_right_click < 30:
            cv2.circle(img, (lmList[12][1], lmList[12][2]), 15, (255, 0, 0), cv2.FILLED)
            pyautogui.rightClick()
            pyautogui.sleep(0.25)
            
        # 5. Scroll (Agar Index aur Middle chipke hue hain)
        if length_move < 30:
            cv2.circle(img, (x8, y8), 15, (0, 255, 255), cv2.FILLED)
            if target_y < prev_y:
                pyautogui.scroll(40) # Scroll Up
            elif target_y > prev_y:
                pyautogui.scroll(-40) # Scroll Down

    cv2.imshow("Smart AI Mouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()