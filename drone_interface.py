# drone_interface.py

from djitellopy import Tello


class DroneInterface:

    def __init__(self):
        self.tello = Tello()

    def connect(self):
        self.tello.connect()
        self.tello.streamon()

    def get_frame(self):
        return self.tello.get_frame_read().frame

    def send_command(self, cmd):
        self.tello.send_rc_control(cmd.lr, cmd.fb, cmd.ud, cmd.yaw)

    def takeoff(self):
        self.tello.takeoff()

    def land(self):
        self.tello.land()