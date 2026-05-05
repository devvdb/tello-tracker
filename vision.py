# vision.py

import cv2
import numpy as np
import config
from models import Detection


class Vision:

    def detect_red(self, frame):

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        mask1 = cv2.inRange(hsv, config.HSV_LOWER_RED1, config.HSV_UPPER_RED1)
        mask2 = cv2.inRange(hsv, config.HSV_LOWER_RED2, config.HSV_UPPER_RED2)

        mask = mask1 + mask2

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if not contours:
            return Detection(found=False)

        largest = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(largest)

        if area < config.AREA_THRESHOLD:
            return Detection(found=False)

        x, y, w, h = cv2.boundingRect(largest)
        cx = x + w // 2
        cy = y + h // 2

        return Detection(found=True, cx=cx, cy=cy, area=area)