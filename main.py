"""
VolumeKnuckle: Control system volume by raising and lowering a fist.
Uses MediaPipe for tracking and Pycaw for Windows audio control.
"""

import cv2
import mediapipe as mp
import numpy as np
from pycaw.pycaw import AudioUtilities

# 1. Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# 2. Initialize Pycaw (Windows Volume Control)
devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume

# Get system volume range (usually something like -65.25 to 0.0)
vol_range = volume.GetVolumeRange()
min_vol = vol_range[0]
max_vol = vol_range[1]

# 3. Initialize Webcam
cap = cv2.VideoCapture(0)
cap.set(3, 1280) # Width
cap.set(4, 720)  # Height

# State Variables
vol = 0
vol_bar = 400
vol_per = 0

def is_fist(landmarks):
    """
    Determines if the hand is a fist by checking if the fingertips 
    are curled below their respective middle knuckles.
    """
    fingertips = [8, 12, 16, 20] # Index, Middle, Ring, Pinky tips
    pips = [6, 10, 14, 18]       # Middle knuckles
    
    # In OpenCV, lower on the screen = higher Y value. 
    # If tips have a higher Y than pips, the fingers are folded down.
    for tip, pip in zip(fingertips, pips):
        if landmarks[tip].y < landmarks[pip].y:
            return False
    return True

while True:
    success, frame = cap.read()
    if not success:
        break
    
    frame = cv2.flip(frame, 1) # Mirror display
    h, w, c = frame.shape
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Check if hand is closed into a fist
            if is_fist(hand_landmarks.landmark):
                # Track the wrist (landmark 0) for stable Y-axis movement
                wrist_y = int(hand_landmarks.landmark[0].y * h)
                wrist_x = int(hand_landmarks.landmark[0].x * w)
                
                # Draw a highlight circle on the wrist
                cv2.circle(frame, (wrist_x, wrist_y), 15, (0, 255, 0), cv2.FILLED)
                
                # Hardware Concept: Linear Potentiometer (Mapping Ranges)
                # Map hand's physical Y range (e.g., 150px to 450px) to the Audio Volume Range
                # Note: Y gets smaller as hand goes UP, so [150, 450] maps to [max_vol, min_vol]
                vol = np.interp(wrist_y, [150, 450], [max_vol, min_vol])
                
                # Map Y range to UI visual elements
                vol_bar = np.interp(wrist_y, [150, 450], [150, 450])
                vol_per = np.interp(wrist_y, [150, 450], [100, 0])
                
                # Apply volume to system
                volume.SetMasterVolumeLevel(vol, None)

    # UI: Draw Volume Bar
    cv2.rectangle(frame, (50, 150), (85, 450), (255, 255, 255), 3) # Outline
    cv2.rectangle(frame, (50, int(vol_bar)), (85, 450), (0, 255, 0), cv2.FILLED) # Fill
    cv2.putText(frame, f'{int(vol_per)}%', (40, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    cv2.imshow("VolumeKnuckle", frame)
    
    # Press 'q' or 'ESC' to quit
    if cv2.waitKey(1) & 0xFF in [27, ord('q')]:
        break

cap.release()
cv2.destroyAllWindows()