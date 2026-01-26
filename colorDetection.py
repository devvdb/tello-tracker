import cv2
import numpy as np
from djitellopy import Tello
import time

# ================== DRONE SETUP ==================
me = Tello()
me.connect()
print("Battery:", me.get_battery())

me.streamon()
time.sleep(1)

print("Taking off...")
me.takeoff()
time.sleep(1)

# ================== FRAME SETTINGS ==================
WIDTH, HEIGHT = 480, 360
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
FRAME_AREA = WIDTH * HEIGHT

# ================== HSV COLOR RANGE (RED) ==================
# These match what you tuned manually
LOWER_RED_1 = np.array([0, 120, 70])
UPPER_RED_1 = np.array([10, 255, 255])

LOWER_RED_2 = np.array([170, 120, 70])
UPPER_RED_2 = np.array([179, 255, 255])

# ================== CONTROL GAINS ==================
YAW_GAIN = 0.55
LR_GAIN  = 0.20
UD_GAIN  = 0.45

MAX_YAW = 85
MAX_LR  = 30
MAX_UD  = 30
MAX_FB  = 35

MIN_FB = 12   # ensures forward movement

# Area-based distance control
AREA_TARGET = 16000
AREA_TOLERANCE = 3000
MIN_AREA = 600

last_yaw = 0

print("\nTracking RED object")
print("Press Q to quit\n")

# ================== MAIN LOOP ==================
while True:
    frame = me.get_frame_read().frame
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Build red mask (two ranges)
    mask1 = cv2.inRange(hsv, LOWER_RED_1, UPPER_RED_1)
    mask2 = cv2.inRange(hsv, LOWER_RED_2, UPPER_RED_2)
    mask = mask1 + mask2

    # Cleanup noise
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    lr = fb = ud = yaw = 0

    if contours:
        biggest = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(biggest)

        if area > MIN_AREA:
            x, y, w, h = cv2.boundingRect(biggest)
            cx = x + w // 2
            cy = y + h // 2

            error_x = cx - CENTER_X
            error_y = CENTER_Y - cy

            # Draw tracking box
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
            cv2.circle(frame, (cx, cy), 5, (0,0,255), -1)

            # -------- YAW (PRIORITY) --------
            yaw = int(np.clip(error_x * YAW_GAIN, -MAX_YAW, MAX_YAW))
            last_yaw = yaw

            # -------- STRAFE (only if aligned) --------
            if abs(yaw) < 25:
                lr = int(np.clip(error_x * LR_GAIN, -MAX_LR, MAX_LR))
            else:
                lr = 0

            # -------- UP / DOWN --------
            if abs(error_y) > 15:
                ud = int(np.clip(error_y * UD_GAIN, -MAX_UD, MAX_UD))
            else:
                ud = 0

            # -------- FORWARD / BACK --------
            if area < AREA_TARGET - AREA_TOLERANCE:
                fb = max(MIN_FB, int((AREA_TARGET - area) / 400))
            elif area > AREA_TARGET + AREA_TOLERANCE:
                fb = -MAX_FB
            else:
                fb = MIN_FB // 2

        else:
            # Object too small → keep searching
            yaw = last_yaw
            fb = MIN_FB

    else:
        # Lost target → continue search
        yaw = last_yaw
        fb = MIN_FB

    # Send movement command
    me.send_rc_control(lr, fb, ud, yaw)

    # Display
    cv2.imshow("Tracking", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ================== SHUTDOWN ==================
print("Landing...")
me.send_rc_control(0, 0, 0, 0)
time.sleep(0.5)
me.land()
me.streamoff()
cv2.destroyAllWindows()
