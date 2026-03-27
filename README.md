# 🔊 VolumeKnuckle

VolumeKnuckle is a computer vision tool that lets you control your computer's system volume purely through hand gestures. Make a fist, raise it to turn the volume up, and lower it to turn the volume down.

## 🧠 The Hardware Concept: Linear Potentiometer
If you have ever pushed a fader up and down on a DJ mixer, you've used a linear potentiometer. It measures physical sliding distance and maps it to a voltage range. 

This code replicates that entirely in software. We track the physical Y-coordinate of your wrist in the real world and mathematically map it (using Numpy's linear interpolation, `np.interp`) to the digital decibel range of your operating system's audio drivers.

## ✨ Features
* **Fist Detection:** Volume changes only trigger when you clench your hand into a fist, preventing accidental volume spikes when you're just moving your hands around.
* **Absolute Tracking:** Your vertical hand position is mapped directly to a volume percentage (0-100%).
* **Visual UI:** Features an on-screen volume bar and percentage counter so you know exactly where your audio levels are sitting.

## 🛠 Tech Stack
* **Python 3.x**
* **MediaPipe Hands:** Used to detect the structural difference between an open hand and a closed fist. 
* **OpenCV (cv2):** Powers the webcam feed and the on-screen Heads-Up Display (HUD).
* **NumPy:** Handles the mathematical range mapping.
* **Pycaw:** Interacts with the Windows Core Audio API to manipulate system volume levels (using the modern, streamlined `.EndpointVolume` API).

## 🚀 Quick Start

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR_USERNAME/VolumeKnuckle.git](https://github.com/YOUR_USERNAME/VolumeKnuckle.git)
cd VolumeKnuckle