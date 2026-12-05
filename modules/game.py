import random

from config.config import RULES, POSSIBLE_GESTURES, GESTURE_MAP


class Player:
    def __init__(self, nickname) -> None:
        self.nickname = nickname
        self.score = 0
        self.gesture = None

    def score_update(self):
        self.score += 1

    def human_choice(self, result):
        self.gesture = None
        mediapipe_gesture = result.gestures[0][0].category_name
        if mediapipe_gesture in GESTURE_MAP:
            self.gesture = GESTURE_MAP[mediapipe_gesture]
            return True
        return False

    def pc_choice(self):
        self.gesture = random.choice(POSSIBLE_GESTURES)


def winner(p1: Player, p2: Player):
    if RULES[p1.gesture] == p2.gesture:
        p1.score_update()
        return p1.nickname
    elif RULES[p2.gesture] == p1.gesture:
        p2.score_update()
        return p2.nickname
    else:
        return "Draw"


def RPS_game(human, pc, result):
    if human.human_choice(result):
        pc.pc_choice()
        return winner(p1 = human, p2= pc)