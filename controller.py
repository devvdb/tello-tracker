# controller.py

import config
from models import ControlCommand


class Controller:

    def compute(self, detection):

        if not detection.found:
            return ControlCommand()

        error_x = detection.cx - config.CENTER_X
        error_y = detection.cy - config.CENTER_Y
        error_area = config.AREA_TARGET - detection.area

        yaw = int(config.KP_YAW * error_x)
        ud = int(config.KP_UD * -error_y)
        fb = int(config.KP_FB * error_area)

        yaw = max(-config.MAX_SPEED, min(config.MAX_SPEED, yaw))
        ud = max(-config.MAX_SPEED, min(config.MAX_SPEED, ud))
        fb = max(-config.MAX_SPEED, min(config.MAX_SPEED, fb))

        return ControlCommand(lr=0, fb=fb, ud=ud, yaw=yaw)