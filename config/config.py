"""config file"""
from pathlib import Path

# Webcam
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ML model from MediaPipe
MODEL_PATH = str(Path(__file__).resolve().parent.parent / "models" / "gesture_recognizer.task")
NUM_HANDS = 1
