import cv2

from config.config import (
    TEXT_FONT,
    SCORE_COLOR, SCORE_SCALE, SCORE_THICKNESS, SCORE_POS_HUMAN, SCORE_POS_PC,
    MESSAGE_COLOR, MESSAGE_SCALE, MESSAGE_THICKNESS, MESSAGE_POS,
)
from modules.game import Player


def draw_score(frame, human: Player, pc: Player):
    cv2.putText(img=frame, text=f"{human.nickname} Score: {human.score}", org=SCORE_POS_HUMAN, fontFace=TEXT_FONT, fontScale=SCORE_SCALE, color=SCORE_COLOR, thickness=SCORE_THICKNESS, lineType=cv2.LINE_AA)
    cv2.putText(img=frame, text=f"{pc.nickname} Score: {pc.score}", org=SCORE_POS_PC, fontFace=TEXT_FONT, fontScale=SCORE_SCALE, color=SCORE_COLOR, thickness=SCORE_THICKNESS, lineType=cv2.LINE_AA)


def draw_round_result(frame, round_winner, pc: Player):
    if round_winner == "Draw":
        cv2.putText(img=frame, text="Draw!", org=MESSAGE_POS, fontFace=TEXT_FONT, fontScale=MESSAGE_SCALE, color=MESSAGE_COLOR, thickness=MESSAGE_THICKNESS, lineType=cv2.LINE_AA)
    elif round_winner is None:
        cv2.putText(img=frame, text="Gesture not recognized", org=MESSAGE_POS, fontFace=TEXT_FONT, fontScale=MESSAGE_SCALE, color=MESSAGE_COLOR, thickness=MESSAGE_THICKNESS, lineType=cv2.LINE_AA)
    else:
        cv2.putText(img=frame, text=f"{pc.nickname} chose {pc.gesture} - {round_winner} wins!", org=MESSAGE_POS, fontFace=TEXT_FONT, fontScale=MESSAGE_SCALE, color=MESSAGE_COLOR, thickness=MESSAGE_THICKNESS, lineType=cv2.LINE_AA)
