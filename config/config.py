"""config file"""
from pathlib import Path

import cv2

# Webcam
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ML model from MediaPipe
MODEL_PATH = str(Path(__file__).resolve().parent.parent / "models" / "gesture_recognizer.task")
NUM_HANDS = 1

# Bounding box (colors in BGR)
BOX_COLOR = (255, 255, 255)
BOX_THICKNESS = 2
BOX_PADDING_LEFT = 20
BOX_PADDING_TOP = 20
BOX_PADDING_RIGHT = 40
BOX_PADDING_BOTTOM = 20

# Label (gesture + confidence)
TEXT_COLOR = (0, 255, 0)
TEXT_THICKNESS = 2
TEXT_SCALE = 0.7
TEXT_FONT = cv2.FONT_HERSHEY_SIMPLEX
TEXT_OFFSET_Y = 30  # distance of the label above the box
TEXT_MIN_Y = 20     # lower limit so the label stays inside the top edge

# Smoothing
BUFFER_SIZE = 10

# Game rules: the key beats the value
RULES = {
    "Paper": "Rock",
    "Rock": "Scissors",
    "Scissors": "Paper",
}
POSSIBLE_GESTURES = list(RULES)

# MediaPipe gestures -> game gestures
GESTURE_MAP = {
    "Victory": "Scissors",
    "Closed_Fist": "Rock",
    "Open_Palm": "Paper",
}
