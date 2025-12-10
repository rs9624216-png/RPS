import mediapipe as mp
import cv2

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils


def detect_gesture(frame):
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if not results.multi_hand_landmarks:
        return "none"

    hand = results.multi_hand_landmarks[0]
    lm = hand.landmark

    # Finger tip indexes
    tip_ids = [4, 8, 12, 16, 20]

    fingers = []

    # Thumb
    if lm[tip_ids[0]].x < lm[tip_ids[0] - 1].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other 4 fingers
    for id in range(1, 5):
        if lm[tip_ids[id]].y < lm[tip_ids[id] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    # Interpret gesture
    if fingers == [0, 0, 0, 0, 0]:
        return "rock"
    elif fingers == [1, 1, 1, 1, 1]:
        return "paper"
    elif fingers == [0, 1, 1, 0, 0]:
        return "scissors"
    elif fingers == [1, 0, 0, 0, 0]:
        return "thumbs_up"

    return "none"
