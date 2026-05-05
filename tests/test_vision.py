# tests/test_vision.py

import numpy as np
import cv2
from vision import Vision

def test_detect_red_square():
    vision = Vision()

    image = np.zeros((360, 480, 3), dtype=np.uint8)

    # draw red square (BGR format)
    cv2.rectangle(image, (200, 150), (260, 210), (0, 0, 255), -1)

    detection = vision.detect_red(image)

    assert detection.found is True