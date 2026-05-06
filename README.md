PROJECT NAME: V1G6C1
STATUS: Working fine  
TYPE: Hand gesture computer control  

WHAT IS THIS PROJECT?
This project uses hand movements to control computer mouse and volume. 
No need to touch keyboard or mouse.

FILES IN PROJECT:
HandTrackingModule.py - Finds hand points  
main.py - Controls mouse and scroll  
volume_control.py - Controls sound volume  

USED TOOLS:
Python 3.10
MediaPipe (hand tracking) 
PyAutoGUI (mouse control)
Pycaw (volume control)

HOW TO RUN:
1. conda create -n vision_v1 python=3.10 -y
2. conda activate vision_v1
3. pip install opencv-python mediapipe pyautogui pycaw comtypes numpy
4. python main.py

NOTE: Works only on Windows

HAND GESTURES:
Move cursor          = Point index finger
Left click           = Pinch thumb + index finger 
Right click          = Pinch thumb + middle finger
Volume control       = Open/close thumb + index gap

MADE BY:
Nitin Kardam
LICENSE:
MIT License - Free to use for study

