# main.py

import cv2
import config
from drone_interface import DroneInterface
from vision import Vision
from controller import Controller
from state_machine import StateMachine, SEARCH, TRACK


def main():

    drone = DroneInterface()
    vision = Vision()
    controller = Controller()
    sm = StateMachine()

    drone.connect()
    drone.takeoff()

    while True:

        frame = drone.get_frame()
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        frame = cv2.resize(frame, (config.FRAME_WIDTH, config.FRAME_HEIGHT))

        detection = vision.detect_red(frame)
        state = sm.update(detection)

        if state == SEARCH:
            drone.tello.send_rc_control(0, 0, 0, 20)
        else:
            cmd = controller.compute(detection)
            drone.send_command(cmd)

        cv2.imshow("Tello Tracker", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    drone.land()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()