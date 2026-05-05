# tests/test_controller.py

from controller import Controller
from models import Detection
import config

def test_centered_object_no_rotation():
    controller = Controller()

    detection = Detection(
        found=True,
        cx=config.CENTER_X,
        cy=config.CENTER_Y,
        area=config.AREA_TARGET
    )

    cmd = controller.compute(detection)

    assert cmd.yaw == 0
    assert cmd.ud == 0