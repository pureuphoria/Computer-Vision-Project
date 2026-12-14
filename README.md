# Interactive Hand-Tracking Particle System

An interactive 2D/3D particle visualizer written in Python that uses your webcam and hand gestures to morph particles into spinning shapes and animated text.

---

## Prerequisites

Before running the project, make sure you have the following:

1. **Python 3.9 – 3.12** installed on your system.
   * Check your version by running:
     ```bash
     python --version
     ```
   * *(On Linux/macOS, you may need to use `python3` instead of `python`.)*
2. **A working webcam** connected to your computer.
3. **MediaPipe Hand Landmarker Model (`hand_landmarker.task`)**:
   * This script requires Google's pre-trained hand landmarker model file in the **same directory** as your Python script.
   * Download `hand_landmarker.task` from the official MediaPipe documentation or via terminal:
     ```bash
     curl -L -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
     ```

---

## Setup & Installation

It is strongly recommended to run this project inside a Python virtual environment (`venv`) so dependencies don't conflict with other projects on your system.

### 1. Create a Virtual Environment

Open your terminal in the project folder and run:

* **Windows:**
  ```bash
  python -m venv venv
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv venv
  ```

### 2. Activate the Virtual Environment

* **Windows (Command Prompt):**
  ```bash
  venv\Scripts\activate
  ```
* **Windows (PowerShell):**
  ```bash
  .\venv\Scripts\Activate.ps1
  ```
* **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

*(You should see `(venv)` appear at the beginning of your terminal prompt.)*

### 3. Install Required Packages

With the virtual environment activated, install the required libraries (`opencv-python`, `mediapipe`, and `pygame`):

```bash
pip install --upgrade pip
pip install opencv-python mediapipe pygame
```

---

## Running the Project

Make sure your folder looks like this:
```text
project-folder/
├── venv/
├── hand_landmarker.task
└── main.py              # (or whatever you named your Python script)
```

Run the script while your `venv` is active:
```bash
python main.py
```

---

## Hand Gesture Controls

Move your hand in front of the webcam to move the particle cluster around the screen, and use these gestures to change shapes:

| Gesture | Particle Mode |
| :--- | :--- |
| **Peace Sign** (Index & middle fingers up) | Displays animated waving text (*"SREDNJA SOLA RAVNE JE ZAKON"*) |
| **Pointing** (Only index finger up) | Spinning 3-arm spiral galaxy |
| **Open Hand** (All 5 fingers extended) | Rotating 3D wireframe cube |
| **Closed Fist** (All fingers curled) | Rotating 3D sphere |

### Quitting the App
* Click on the **Webcam Hand Tracking** window and press **`q`**, or close the **Interactive Particle System** Pygame window.
