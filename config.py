import numpy as np

# ================== FRAME SETTINGS ==================
WIDTH, HEIGHT = 480, 360
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2

# ================== RED HSV RANGE ==================
LOWER_RED_1 = np.array([0, 120, 70])
UPPER_RED_1 = np.array([10, 255, 255])
LOWER_RED_2 = np.array([170, 120, 70])
UPPER_RED_2 = np.array([179, 255, 255])

# ================== CONTROL GAINS ==================
YAW_GAIN = 0.4
UD_GAIN  = 0.4
FB_GAIN  = 0.002

MAX_YAW = 50
MAX_UD  = 30
MAX_FB  = 25

AREA_TARGET = 15000
MIN_AREA = 800

