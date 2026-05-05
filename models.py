# models.py

class Detection:
    def __init__(self, found=False, cx=0, cy=0, area=0):
        self.found = found
        self.cx = cx
        self.cy = cy
        self.area = area


class ControlCommand:
    def __init__(self, lr=0, fb=0, ud=0, yaw=0):
        self.lr = lr
        self.fb = fb
        self.ud = ud
        self.yaw = yaw