import cv2
import mediapipe as mp  # type: ignore
import time

from modules.ui import draw_score, draw_round_result
from modules.detector import create_detector
from modules.box_drawer import Box_drawer
from modules.game import Player, RPS_game
from config.config import FRAME_WIDTH, FRAME_HEIGHT, HUMAN_NICKNAME, PC_NICKNAME, MESSAGE_DURATION

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

detector = create_detector()
box_drawer = Box_drawer()

human = Player(HUMAN_NICKNAME)
pc = Player(PC_NICKNAME)
message = ""
message_time = time.monotonic()

while True:
    ret, frame = cap.read()
    if not ret:
        break
    key = cv2.waitKey(1) & 0xFF
    frame = cv2.flip(frame, 1)
    frame_RGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_RGB)
    time_sec = time.monotonic()
    timestamp_ms = int(time_sec * 1000)
    result = detector.recognize_for_video(image=mp_image, timestamp_ms=timestamp_ms)
    if result.hand_landmarks:
        box_drawer.draw_bbox(result=result, frame=frame)
        if key == ord("c"):
            round_winner = RPS_game(human, pc, result)
            message = round_winner
            message_time = time.monotonic()
    if (time.monotonic() - message_time) < MESSAGE_DURATION and message != "":
        draw_round_result(frame, message, pc)
    draw_score(frame, human, pc)
    cv2.imshow("Frame", frame)
    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
detector.close()
