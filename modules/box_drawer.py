import cv2
from collections import deque

from config.config import (
    FRAME_HEIGHT, FRAME_WIDTH,
    BOX_COLOR, BOX_THICKNESS,
    BOX_PADDING_LEFT, BOX_PADDING_TOP, BOX_PADDING_RIGHT, BOX_PADDING_BOTTOM,
    TEXT_COLOR, TEXT_THICKNESS, TEXT_SCALE, TEXT_FONT, TEXT_OFFSET_Y, TEXT_MIN_Y,
    BUFFER_SIZE,
)


class Box_drawer:
    def __init__(self) -> None:
        self.buffer = deque(maxlen=BUFFER_SIZE)

    def draw_bbox(self, result, frame) -> None:
        (min_x, min_y), (max_x, max_y) = self.min_max_calc(result.hand_landmarks[0])
        (min_x_px, min_y_px) = self.to_pixel((min_x, min_y), FRAME_WIDTH, FRAME_HEIGHT)
        (max_x_px, max_y_px) = self.to_pixel((max_x, max_y), FRAME_WIDTH, FRAME_HEIGHT)

        top_left = (min_x_px - BOX_PADDING_LEFT, min_y_px - BOX_PADDING_TOP)
        bottom_right = (max_x_px + BOX_PADDING_RIGHT, max_y_px + BOX_PADDING_BOTTOM)
        cv2.rectangle(img=frame, pt1=top_left, pt2=bottom_right, color=BOX_COLOR, thickness=BOX_THICKNESS)

        gesture = result.gestures[0][0].category_name
        confidence = result.gestures[0][0].score
        label_pos = (max(top_left[0], 0), max(min_y_px - TEXT_OFFSET_Y, TEXT_MIN_Y))
        cv2.putText(img=frame, text=f"{gesture} {confidence:.0%}", org=label_pos, fontFace=TEXT_FONT, fontScale=TEXT_SCALE, color=TEXT_COLOR, thickness=TEXT_THICKNESS, lineType=cv2.LINE_AA)

    def min_max_calc(self, hand_landmarks) -> tuple[tuple[float, float], tuple[float, float]]:
        min_x, min_y = 1, 1
        max_x, max_y = 0, 0
        for point in hand_landmarks:
            if point.x > max_x:
                max_x = point.x
            if point.y > max_y:
                max_y = point.y
            if point.x < min_x:
                min_x = point.x
            if point.y < min_y:
                min_y = point.y
        return (min_x, min_y), (max_x, max_y)

    def to_pixel(self, point, width, height) -> tuple[int, int]:
        return int(point[0] * width), int(point[1] * height)
